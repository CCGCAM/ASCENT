# ASCENT

**Advancing hyperSpectral imaging for Cross-scale Ecosystem fuNctioning and vegeTation research**

[![Quarto](https://img.shields.io/badge/Built%20with-Quarto-39729E)](https://quarto.org/)
[![NWO](https://img.shields.io/badge/Funding-NWO%20GO-007A87)](https://www.nwo.nl/en)

*From hyperspectral Earth observation to ecosystem understanding.*

## About ASCENT

ASCENT is a collaborative research programme funded by the Dutch Research Council (NWO) under the GO programme, in collaboration with the Netherlands Space Agency (NLSA). The project advances hyperspectral Earth observation to understand vegetation functioning, biodiversity and ecosystem responses to climatic and anthropogenic stressors across spatial and temporal scales.

ASCENT integrates satellite, airborne, UAV and ground-based observations with radiative transfer modelling, machine learning and process-based vegetation models. By linking plant functional traits and photosynthetic activity with carbon, water and energy fluxes, the programme aims to move beyond monitoring vegetation change towards understanding ecosystem processes and supporting adaptive management.

The project exploits complementary observations from PRISMA, EnMAP, DESIS, Sentinel-2, Sentinel-5P/TROPOMI, FLEX and CHIME, among other missions.

## Scientific objectives

- **O1 — Data harmonisation:** Develop consistent, gap-filled, analysis-ready hyperspectral datasets across sensors and scales.
- **O2 — Retrieval and validation:** Develop physics-based, uncertainty-aware approaches to retrieve vegetation traits and solar-induced chlorophyll fluorescence (SIF).
- **O3 — Ecosystem monitoring:** Characterise the spatial and temporal variability of plant functional traits and ecosystem functioning.
- **O4 — Process understanding:** Investigate how environmental drivers regulate vegetation physiology and carbon, water and energy exchange.
- **O5 — Adaptive management:** Translate Earth observation and ecosystem modelling into actionable knowledge for ecosystem management and restoration.

## Work packages

| WP | Research focus |
| --- | --- |
| WP1 | Cross-sensor harmonisation |
| WP2 | Extension of FLEX photosynthesis algorithms to other hyperspectral datasets |
| WP3 | Coupled surface–atmosphere retrieval |
| WP4 | Multiscale hyperspectral retrieval of plant functional traits |
| **WP5** | **FLEX calibration and validation and ecosystem functioning across scales towards CHIME** |
| WP6 | SIF retrieval and harmonisation across TROPOMI and FLEX |
| WP7 | Boreal forest responses to climatic stressors |
| WP8 | Nitrogen deposition and ecosystem functioning |
| WP9 | Carbon cycle and ecosystem modelling using Earth observation |
| WP10 | Environmental digital twin and predictive geospatial AI |
| WP11 | Project coordination, networking and knowledge exchange |

## FLEX calibration and validation (WP5)

WP5 establishes a multiscale framework for the calibration and validation (Cal/Val) of ESA's Fluorescence Explorer (FLEX) mission, building on the ESA-approved **FLORA** project (*FLEX Leaf Observation and Retrieval via hybrid Approaches*, reference PP0106840).

The research integrates field spectroscopy, fluorescence observations, biochemical and physiological measurements, UAV and airborne hyperspectral and thermal imagery, LiDAR and satellite observations. Physics-based radiative transfer models and machine learning support plant trait retrieval, spatial upscaling and uncertainty quantification.

Key activities include:

- Validation of FLEX Level-2B solar-induced fluorescence (SIF) products.
- Validation of FLEX Level-2C vegetation products, including chlorophyll and carotenoid content, leaf area index (LAI) and fraction of absorbed photosynthetically active radiation (fAPAR).
- Harmonised field sampling using Elementary Sampling Units (ESUs) and coordinated observations at Loobos, Speulderbos and Cabauw in the Netherlands.
- Linking vegetation functional traits and SIF with gross primary productivity (GPP) and latent heat flux.
- Assessment of retrieval transferability across ecosystems, spatial scales and satellite missions, including CHIME.

WP5 is hosted by Wageningen University in collaboration with the University of Twente and Leiden University. The supervisory team includes Carlos Camino, Christiaan van der Tol and Lammert Kooistra.

## Consortium

ASCENT is coordinated by Wageningen University and brings together expertise in Earth observation, atmospheric physics, plant physiology, ecology, data science and ecosystem modelling from:

- Wageningen University (WU)
- University of Twente (UT/ITC)
- Leiden University (ULEI)
- Utrecht University (UU)
- Delft University of Technology (TU Delft)
- Vrije Universiteit Amsterdam (VU)
- Netherlands Institute of Ecology (NIOO-KNAW)
- SRON Space Research Organisation Netherlands

**Project coordinator:** Prof. Dr. Lammert Kooistra, Wageningen University.

## About this repository

This repository contains the source code and content for the ASCENT research website. The website is developed using [Quarto](https://quarto.org/) and is intended to provide a central platform for communicating project objectives, work packages, research sites, field campaigns, publications, software and open science outputs.

The proposed structure is inspired by the [HYDRA-EO website](https://hydra-eo.eu/), with scientific content maintained in Quarto and deployment through GitHub Pages.

### Repository structure

```text
ASCENT/
├── index.html             # Standalone public landing page
├── assets/                # Landing page CSS and original conceptual artwork
├── quarto/                # Editable Quarto website source (.qmd)
│   ├── _quarto.yml
│   ├── index.qmd
│   ├── wp01.qmd ... wp11.qmd
│   └── flex-calval.qmd    # Dedicated FLEX / FLORA page
├── docs-quarto/           # Published HTML documentation
├── scripts/build.sh       # Render and replace published documentation
├── .github/workflows/     # Optional Quarto build validation
└── .nojekyll
```

### Publish immediately with GitHub Pages

1. Copy the contents of this folder (including hidden files) into the repository root.
2. Commit and push to `main`.
3. In **Settings → Pages**, select **Deploy from a branch**, `main`, and `/(root)`; save.
4. Open `https://ccgcam.github.io/ASCENT/` (adjust for the actual owner/repository).

The included HTML pages are ready for a static host. They were generated from the same Markdown content using Pandoc and a lightweight HTML template, not the Quarto CLI. A native Quarto render is recommended for subsequent updates; it changes only the documentation area, not the landing page. GitHub Pages availability and visibility depend on repository settings and plan; do not assume a private repository means a private website.

### Edit and build locally

Install [Quarto](https://quarto.org/docs/get-started/), then run from the repository root:

```bash
quarto preview quarto
bash scripts/build.sh
```

Review and commit `quarto/`, `docs-quarto/` and any other changed files. To preview the complete site, including the independent landing page:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/`. On Windows, if Bash is unavailable, run `quarto render quarto`, then replace the contents of `docs-quarto/` with `quarto/_site/` (copy the contents, not the directory itself).

The optional GitHub Actions workflow checks a Quarto render when manually triggered and uploads a build artifact for review; it does not deploy or commit files. The branch-based publishing method above remains the default.

## Open science and contributions

ASCENT aims to share approved datasets, research methods, software and publications in accordance with FAIR principles and applicable consortium, data-access and licensing agreements. Contributions to the website should be submitted through GitHub issues or pull requests and reviewed before publication.

## Acknowledgements

ASCENT is supported by NWO under the programme *Use of space infrastructure for vegetation research*, implemented in collaboration with NLSA. The FLEX Cal/Val activities build on the ESA-approved FLORA project and complementary research infrastructures, including the ICOS network.

---

*Website under development. Scientific content and project information are subject to consortium review before public release.*

## Website development

Website developed and maintained by Laboratory of Geo-information Science and Remote Sensing (GRS), Wageningen University.

- Source: [CCGCAM/ASCENT](https://github.com/CCGCAM/ASCENT)
- Planned GitHub Pages URL: <https://ccgcam.github.io/ASCENT/>

Website development credit is distinct from scientific authorship and programme coordination.

## Institutional branding

The landing page and Who we are section show separate funding and consortium areas. See `assets/logos/README.md` for logo provenance and `python scripts/fetch-logos.py` to cache the identified logo files locally before publishing. The root `index.html` remains independent; GitHub Pages can deploy from `main` / `(root)`.

## Funding and mission collaboration

The shared website footer links to the [NWO vegetation research call](https://www.nwo.nl/en/calls/use-of-space-infrastructure-for-vegetation-research) and the [NLSA GO programme](https://www.nlsa.nl/en/what-does-nlsa-do/stimulate-innovation/science-support/go-programme/). ESA recognition appears only in the FLEX/FLORA and WP5 sections. The ESA logo is referenced from the official brand centre; confirm applicable ESA logo authorisation before publishing, and place the approved asset at `assets/logos/esa.svg`. The site falls back to the organisation name if the image is unavailable.

### Homepage scientific figure

`assets/ascent-study-design.webp` is the study design figure supplied from the ASCENT proposal. The homepage links to its full-resolution version. Confirm permission for public dissemination of the source figure and its underlying basemap imagery before publishing.
