# Lesson 5 · SSO and CI/CD

Part of [Course 7: Deploying for Customers](../README.md).


### How SSO works (OIDC)

Enterprises sign in through their own identity provider, like Microsoft Entra ID or Okta. Your app never sees a password. The user opens the app, and is redirected to the company's login page, with multi-factor authentication. The Angular app receives tokens, using the OpenID Connect standard. Every API call sends the token, and FastAPI verifies it and reads the user's groups. Those groups map to roles, and the roles decide what data the user can see, including which documents RAG may retrieve.

**User** (opens Loan Ops Copilot) → **Identity provider** (Entra ID or Okta login) → **Angular app** (receives tokens) → **FastAPI** (verifies token, reads groups) → **Permissions** (groups → roles → data)

### Verifying a token in FastAPI

Here's how the API verifies a token. Fetch the identity provider's public signing keys. Decode the token, checking its signature, the audience, which must be your API, and the issuer, which must be the company's tenant. If any check fails, the request is rejected. Then FastAPI's dependency injection hands the verified user, and their groups, to every endpoint.

```python
import jwt                                   # PyJWT
jwks = jwt.PyJWKClient(JWKS_URL)                 # from the IdP's OIDC metadata

def current_user(authorization: str = Header(...)) -> User:
    token = authorization.removeprefix("Bearer ")
    key = jwks.get_signing_key_from_jwt(token).key
    claims = jwt.decode(token, key, algorithms=["RS256"],
                        audience=API_CLIENT_ID, issuer=ISSUER)
    return User(id=claims["oid"], groups=claims.get("groups", []))

@app.get("/ask")
def ask(q: str, user: User = Depends(current_user)): ...
```

### CI/CD pipeline

Now the pipeline that ships every change. On each pull request, run the unit tests and the quick evals. When it merges, build the Docker image, and push it to ECR. Deploy to staging automatically, and run the full eval suite there. A person approves the release, and it rolls out to production, a few containers at a time, so users never see downtime.

**Pull request** (unit tests + quick evals) → **Merge to main** (build image, push to ECR) → **Deploy to staging** (terraform apply + full evals) → **Approve** (a person signs off) → **Production** (rolling deploy)

### No stored cloud keys in CI

One important detail. Don't store AWS access keys in your CI system. Instead, GitHub Actions requests a short-lived identity token, and AWS trusts that token to assume a narrowly scoped deployment role. The credentials last only for that job, so there's nothing to leak or rotate.

```python
# .github/workflows/deploy.yml
permissions:
  id-token: write          # lets GitHub request an OIDC token
  contents: read

steps:
  - uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: arn:aws:iam::123456789012:role/loan-ops-deployer
      aws-region: us-east-1
```

### Sign-in in the Angular app

On the Angular side, use the identity provider's official library. For Microsoft Entra ID, that's MSAL. Use the authorization code flow with PKCE, the current standard for browser apps. Request an access token specifically for your API. An HTTP interceptor attaches it to every API call as a bearer token. And prefer keeping tokens in memory rather than local storage, which is easier for malicious scripts to read.

- Use the identity provider's library (e.g. MSAL for Entra ID)
- Authorization code flow with PKCE
- Request an access token for your API's scope
- Attach it as "Authorization: Bearer ..." on API calls
- Prefer in-memory token storage

### From groups to permissions

Map identity provider groups to roles in your app. Analysts can read loans and ask policy questions. Supervisors can also approve writes, like recorded payments. Collections staff can see collections documents in RAG. And anyone without a matching group gets no access at all. Deny by default.

| Identity provider | Your app |
| --- | --- |
| Group: Loan-Ops-Analysts | role: analyst → read loans, ask policies |
| Group: Loan-Ops-Supervisors | role: supervisor → approve writes |
| Group: Collections | role: collections → collections docs |
| No matching group | no access |

### Environments and approvals

Each environment has its own rules. Dev deploys automatically on every merge. Staging deploys automatically too, and runs the full eval suite. Production needs a manual approval, and rolls out gradually. And rollback is simple: redeploy the previous image tag. Because images are tagged by commit, you always know exactly what you're going back to.

| Environment | How it deploys |
| --- | --- |
| dev | every merge, automatically |
| staging | automatically + full evals |
| prod | manual approval, rolling update |
| rollback | redeploy the previous image tag |

### Common mistakes

Common mistakes here. Skipping the audience check on tokens, which lets tokens meant for another app work on yours. Long-lived cloud keys stored in CI. Deploying an image tagged latest. And having no rollback plan. Practice rolling back before you need to.

| Mistake | Fix |
| --- | --- |
| Skipping the audience check | verify aud and iss |
| Long-lived CI cloud keys | OIDC federation |
| Deploying 'latest' | deploy a specific commit tag |
| No rollback plan | keep previous images ready |

### Protecting the pipeline

The pipeline itself is a target, so protect it. Protect the main branch, so changes need review before they merge. Use deployment environments with required reviewers for production. Give staging and production separate cloud roles, so a staging job can never touch production. Pin third party CI actions to trusted versions. And review changes to the pipeline just as carefully as application code.

- Protected main branch: reviews required to merge
- Deployment environments with required reviewers
- Separate cloud roles for staging and production
- Pin third-party CI actions to trusted versions
- Pipeline changes get the same review as code

### Quick check

**A token was issued for a different application. What check rejects it?**

- A. Signature only
- B. Audience (aud) check
- C. Token length
- D. Expiry far in the future

<details><summary>Answer</summary>

**B.** The audience must be your API.

</details>
