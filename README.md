# jcm.

My small static professional website. Plain HTML, CSS and JavaScript, with no build dependencies.

## Structure

- `site/index.html`: homepage, styles and interactions.
- `site/cv/index.html`: redirect to the CV PDF.
- `site/cv/Jonathan-Carson-McGeary-CV.pdf`: tagged CV download.
- `site/favicon.svg` and `site/favicon-dark.svg`: theme aware favicons.

## Updating the CV

Replace `site/cv/Jonathan-Carson-McGeary-CV.pdf` directly.

## Deployment

GitHub Actions deploys `site/` to GitHub Pages on pushes to `main`.
