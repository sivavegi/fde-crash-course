"""Lesson 5 · Behavioral stories: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Example story (STAR)
# ----------------------------------------------------------------------

S: Our loan servicing portal had a 9-second page load; branch staff complained.
T: As frontend lead, I owned fixing it before a regulatory deadline.
A: Profiled the app, found 40 sequential API calls; worked with the
   backend team to add one aggregated endpoint; added caching and
   lazy loading; set up performance tests in CI.
R: Load time fell to 1.8 s; complaints dropped; the CI checks
   caught two later regressions before release.
