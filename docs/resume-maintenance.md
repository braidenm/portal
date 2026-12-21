# Resume maintenance

Updated 2026-10-20. The owner confirmed Auth0/FGA, tenant-level KMS, Lucene/semantic search and the supplied
architecture/observability work belong to Pax8. Prior multi-unit retail management is seven-plus years, replacing
the older six-year wording. No retail employer or dates are invented. On December 21, 2026, the owner requested
AI-assisted engineering and team enablement in the resume, superseding the earlier AI exclusion. Keep the shared
agent skills and delivery workflow under personal engineering; do not infer employer-wide adoption or model research.

The resume is two US Letter pages with selectable, single-column text and clickable contact/evidence links.
Existing employer titles, chronology, qualifications and numerical results are retained. Webhook timing describes
dispatch in a load test, not a production SLA or remote-delivery completion. Personal work is separately labeled.

## Generate And Verify

`scripts/generate_resume.py` is the canonical source; `public/resume/Braiden_Miller.pdf` is the published output.
Use a development virtual environment, not the production application runtime:

```text
python -m pip install -r scripts/resume-requirements.txt
python scripts/generate_resume.py
python scripts/test_resume.py
pdftoppm -png public/resume/Braiden_Miller.pdf tmp/resume
```

Inspect both rendered pages for clipping, collisions, readable type and balanced spacing. The automated test checks
two-page letter format, confirmed career and AI-workflow text, links and byte-for-byte regeneration of the PDF.
Pinned ReportLab and invariant metadata keep checked-in output reproducible. PR CI runs this test as well as the
frontend content tests/build; it does not prove native PDF-viewer rendering on a phone.

## Synchronize The App

Mirror the generator, `test_resume.py`, `resume-requirements.txt` and generated PDF to the corresponding
`web/apps/platform-web/scripts/` and `public/resume/` paths in `braidenm/platform-demo`. Run the Python test there
and compare source/PDF SHA-256 values across both repos. Each remains independently buildable.

Update the revision query on every public resume link together with its assertions. This revision is
`v=20261221-1` in `ResumeViewer.jsx` and the app's `BraidenAboutPage.tsx`; the actual PDF path remains compatible.
Use separate reviewed PRs, wait for their exact-head checks, and compare deployed PDF hashes after publication.
Platform Demo retains the earlier fixed export in engineering record 103; its sibling `staff-ai-refresh.md`
records this revision. Feature 021 owns public documentation/profile presentation. No new ADR or domain/API change is introduced.

Owner wording refinement, 2026-10-20: multiple domains extracted; no Elasticsearch cutover duration; redundant KMS
calls reduced by 90% through efficient data use and just-in-time access. This supersedes the prior KMS count-based
wording and sprint duration in the public resume and career profile.

Hiring-story refinement, 2026-11-27: lead with product/engineering planning and planned releases delivered on
schedule. Explain synchronized domain extraction, verified parity and the tested path back to the original app.
Describe repeatable delivery patterns supporting same-day customer fixes without promising an SLA or that
every incident is resolved the same day. Retain roles/dates, numerical results and load-test scope. The project
evidence link now opens the public media-removal walkthrough; the source repository is private.

Generate and verify on the pinned Linux dependency set used by CI. Windows zlib-ng can produce different
compressed bytes despite equal decoded page streams/text/metadata; never weaken the exact regeneration
assertion to accept that difference. Compare artifact hashes across both repositories and both public endpoints.
