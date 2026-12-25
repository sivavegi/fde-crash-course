"""Lesson 5 · SSO and CI/CD: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Verifying a token in FastAPI
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# No stored cloud keys in CI
# ----------------------------------------------------------------------

# .github/workflows/deploy.yml
permissions:
  id-token: write          # lets GitHub request an OIDC token
  contents: read

steps:
  - uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: arn:aws:iam::123456789012:role/loan-ops-deployer
      aws-region: us-east-1
