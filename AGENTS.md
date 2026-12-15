# Agent notes

## Project
Winston Cheong's GitHub Pages user site. Hub homepage at the root
(`index.md`); profile views as directories (`academia/` migrated from
`winstoncheong/academic-webpage` on 2026-12-15). Add `developer/`, `quant/`,
or `mlops/` only when there is real content for them; Winston's call.

## Source of truth
Edit Markdown, not generated HTML (`*.html` is gitignored build output):
- `index.md` (hub)
- `academia/index.md`, `academia/latex.md`, `academia/teaching.md`,
  `academia/resources.md`
- `academia/lect/*/index.md`, `academia/recit/*/index.md`
- `academia/archive/*/index.md`

## Build
```bash
python scripts/build.py
```
Requirements: Python, Pandoc. The script renders every Markdown source with
`templates/page.html`, links `assets/site.css`, and passes `$root$`
(academia section) and `$hub$` (site root) prefixes to the template.

## Archives
`academia/archive/vectors/` holds PDF copies of *Vectors* (Rowan Mathematics
Department newsletter), Vol. 7 No. 1 through Vol. 11 No. 1, indexed in its
`index.md` with source URLs and SHA-256 prefixes. Keep the index in sync if
issues are added. This is the pattern for tracking archival material on the
public site: assets in the repo, an index page recording provenance.

## Deploy
GitHub Pages workflow `.github/workflows/static.yml` installs Pandoc, runs
`python scripts/build.py`, and uploads the whole repo. The old
`academic-webpage` repo stays live until redirect stubs are approved and
left in its place; do not delete it.
