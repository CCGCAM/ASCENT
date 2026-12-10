# ASCENT

Advancing hyperSpectral imaging for Cross-scale Ecosystem fuNctioning and vegeTation research.

Research website for the NWO GO programme. Developed and maintained by the Laboratory of Geo-information Science and Remote Sensing (GRS), Wageningen University.

## Repository

- `index.html`: standalone landing page.
- `assets/`: shared stylesheet, scientific figures and institutional logo assets.
- `quarto/`: editable scientific content.
- `docs-quarto/`: published HTML pages.

## Publish

GitHub Pages: Settings → Pages → Deploy from a branch → `main`, `/ (root)`. The included HTML is ready to serve without a build step.

GitLab Pages: use the included `.gitlab-ci.yml` to publish the static files.

## Edit scientific content

Edit the `.qmd` files, then run `bash scripts/build.sh` with Quarto installed. Review the rendered pages before committing.

## Figures and institutional marks

The hero map is cropped from the supplied ASCENT proposal figure. The spectral plot is supplied artwork with a colour-only adaptation; the original is linked. Its provenance and interpretation should be confirmed before external publication. Institutional marks retain their source artwork and require the relevant permissions. Missing logo files have text fallbacks; see `assets/logos/README.md`.

Scientific content is based on the ASCENT and FLORA proposals. Publish campaign records and outputs only after consortium approval.
