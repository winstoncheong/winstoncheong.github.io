# winstoncheong.github.io

Winston Cheong's user site: a hub homepage at the root with profile views as
paths. `academia/` holds the academic webpage (migrated 2026-12-15 from
`winstoncheong/academic-webpage`, which stays live until redirect stubs
replace it). Further views (`developer/`, `quant/`, `mlops/`) are added only
when they have real content.

Content is authored in Markdown and rendered to HTML at deploy time:

```bash
python scripts/build.py
```

Requirements: Python and Pandoc. Generated HTML is gitignored. GitHub Pages
deployment runs the same build in `.github/workflows/static.yml`.

Archives kept on the site:

- `academia/archive/vectors/` — *Vectors*, the Rowan University Mathematics
  Department newsletter, Vol. 7 No. 1 (Nov 2013) through Vol. 11 No. 1
  (Feb 2018), with an index recording dates, sources, and checksums.
