# Braiden Miller - Portfolio

Source for [braidenmiller.com](https://braidenmiller.com/): professional experience,
personal engineering projects, approach, and contact.

## Start here

| You need to… | Guide |
| --- | --- |
| Explore the portfolio | [Live site](https://braidenmiller.com/) |
| Update copy, projects, or layout | [Content ownership and review](docs/README.md#update-the-site) |
| Update the PDF | [Resume generation and mirroring](docs/resume-maintenance.md) |
| Understand the demo's architecture | [Public engineering guides](https://app.braidenmiller.com/about/developer/overview) |

This repository owns the deployed portfolio frontend. Platform Demo owns the
separate in-app profile and contact backend. The portfolio currently uses direct
email, LinkedIn, and phone links. A future form needs its own Platform Demo route
admission and delivery work.

## Develop and verify

Install from the committed npm lockfile (npm 11) and start the React 19 / MUI 9 /
React Router 8 / Vite development server on http://localhost:3000:

```text
npm ci
npm start
```

Before review:

```text
npm test
npm run build
npm run preview
```

The PR workflow also checks exact PDF regeneration with pinned Python
dependencies. Use the [review checklist](docs/README.md#review-a-change) for
layout, navigation, accessibility, and resume checks. Tests run on Vitest
with jsdom; `npm run build` writes `build/`, which the Docker image serves with
nginx. The Dockerfile's build stage pins the Node release (26, the Active LTS
line); PR CI reads it from there, so the image and CI always use the same Node.

## Release

1. Pass the current-head Portfolio CI checks.
2. Merge the reviewed PR; the main-branch workflow publishes a source-labelled image.
3. Home Lab Infrastructure's scheduled `Stage portfolio image pin` workflow stages a
   `release/portfolio/<commit>` branch pinning that image digest; open its prefilled PR from the run summary.
4. Verify the private preview, promote through Argo Rollouts, and check both public hostnames, assets, resume, and contact links.
5. Confirm the active Rollout is Healthy and retains the reviewed source and image digest.

See [LICENSE](LICENSE) for terms.
