# docs/ — GitHub Pages site

Everything in this folder is published to GitHub Pages by
`.github/workflows/pages.yml` whenever a change to `docs/` lands on `main`.

| File | Purpose |
|---|---|
| `Bookshelf-Pipeline-Evaluation.html` | The evaluation page (single self-contained HTML file). |
| `index.html` | Site root; redirects to the evaluation page. |
| `.nojekyll` | Tells Pages to serve files as-is, without a Jekyll build. |

## How to edit the page

1. Create a branch and edit `docs/Bookshelf-Pipeline-Evaluation.html`.
2. Preview locally by opening the file in a browser (no build step needed).
3. Open a pull request into `main`.
4. After the PR is merged, the workflow redeploys the site within a minute or two.
   Progress is visible in the repository's **Actions** tab.

## Notes

- Links in the "audit" section point to files on GitHub
  (`AUDIT_URL` in the page script). Because the repository is private, those
  links only open for people who have access to the repository.
- Fonts are loaded from Google Fonts; the page still works offline with
  fallback fonts.
