from pathlib import Path
import re

import mistune


DATA = {
    1: (
        "Wageningen University",
        "Dainius Masiliūnas; Nandika Tsendbazar",
        "Create harmonised, gap-filled hyperspectral data cubes so observations from different sensors can be compared and used by the other work packages.",
        [
            "**WP1.1 — Cross-sensor harmonisation:** align spatial and spectral properties of satellite observations.",
            "**WP1.2 — Temporal gap filling:** reconstruct missing observations while retaining provenance and uncertainty.",
            "**WP1.3 — Atmospheric correction:** work with WP3 to produce consistent surface-reflectance data cubes.",
            "**WP1.4 — Validation:** test the cubes against simulations, overlapping observations and field reference data.",
        ],
    ),
    2: (
        "University of Twente",
        "Christiaan van der Tol; Michiel van der Molen; Karin Rebel",
        "Extend FLEX photosynthesis retrieval methods to field, airborne and other hyperspectral observations, then assess how their products can inform ecosystem models.",
        [
            "**WP2.1 — Proximal and airborne observations:** assess methods for deriving photosynthetic products close to the canopy.",
            "**WP2.2 — Other satellite missions:** adapt the retrievals to hyperspectral data beyond FLEX.",
            "**WP2.3 — Model link:** connect remotely sensed photosynthesis variables with land-surface modelling.",
        ],
    ),
    3: (
        "Leiden University",
        "Marco Visser; Bastiaan van Diedenhoven",
        "Develop a physically consistent retrieval that estimates atmospheric and vegetation properties together from satellite radiance, reducing biases introduced by separate correction steps.",
        [
            "**WP3.1 — Synthetic benchmark:** simulate coupled atmosphere–canopy signals for realistic missions and ecosystems.",
            "**WP3.2 — Forward model:** build a modular model for radiance, polarisation and fluorescence observations.",
            "**WP3.3 — Coupled retrieval:** develop and validate CO2M–CHIME retrievals over relatively homogeneous ecosystems.",
            "**WP3.4 — Time series:** add spatial and temporal constraints in collaboration with WP1.",
            "**WP3.5 — Stress tests:** evaluate the retrieval in heterogeneous ecosystems with other WPs.",
        ],
    ),
    4: (
        "University of Twente",
        "Roshanak Darvishzadeh; Haidi Abdullah; Stefan Dekker",
        "Retrieve plant functional traits from field to satellite scale and test whether the methods remain reliable across ecosystems, sensors and spatial scales.",
        [
            "**WP4.1 — Ground reference:** collect and harmonise field and laboratory measurements for calibration.",
            "**WP4.2 — Multiscale retrieval:** develop models that link leaf, canopy, airborne and satellite observations.",
            "**WP4.3 — Transferability:** benchmark retrievals across ecosystems, scales and missions.",
            "**WP4.4 — Trait products:** quantify uncertainty and produce spatially explicit trait maps.",
        ],
    ),
    5: (
        "Wageningen University",
        "Carlos L. Camino González; Christiaan van der Tol; Lammert Kooistra",
        "Validate FLEX fluorescence and vegetation products with coordinated field and airborne measurements, then examine how those products relate to ecosystem carbon and water fluxes.",
        [
            "**WP5.1 — FLEX Cal/Val:** implement the FLORA reference-measurement framework at forest and grassland sites.",
            "**WP5.2 — Hybrid retrieval and scaling:** combine radiative-transfer models and machine learning across observation scales.",
            "**WP5.3 — Ecosystem functioning:** relate traits and SIF to productivity and latent heat flux.",
            "**WP5.4 — CHIME transfer:** adapt retrievals and scaling methods to CHIME observations.",
        ],
    ),
    6: (
        "Wageningen University",
        "Folkert Boersma; Gerbrand Koren; Christiaan van der Tol",
        "Produce consistent solar-induced fluorescence (SIF) retrievals from TROPOMI and FLEX for analysing vegetation activity and evaluating ecosystem models across Europe.",
        [
            "**WP6.1 — TROPOMI SIF:** improve the retrieval algorithm and its consistency with the historical SIF record.",
            "**WP6.2 — FLEX SIF:** develop and harmonise fluorescence retrievals for FLEX.",
            "**WP6.3 — Validation:** compare satellite SIF with WP5 reference data and ecosystem flux observations.",
            "**WP6.4 — Combined products:** connect SIF with hyperspectral vegetation-trait information.",
        ],
    ),
    7: (
        "Vrije Universiteit Amsterdam",
        "Sander Houweling; Thomas Janssen; Bor-Ting Jong",
        "Use physically consistent satellite retrievals and vegetation models to understand how boreal ecosystems respond to drought, heat and related climate pressures.",
        [
            "**WP7.1 — Boreal drought:** characterise dry and hot events using multiple satellite observations.",
            "**WP7.2 — Vegetation response:** assess properties and functioning with improved hyperspectral retrievals.",
            "**WP7.3 — Atmospheric CO2:** test links between coupled surface–atmosphere retrieval and CO2 estimates.",
            "**WP7.4 — Process models:** evaluate vegetation-process representation in a dynamic global vegetation model.",
        ],
    ),
    8: (
        "Netherlands Institute of Ecology (NIOO-KNAW)",
        "Ciska Veen; Stefan Dekker; Benjamin Delory",
        "Test how hyperspectral observations can reveal changes in ecosystem functioning under nitrogen deposition, from controlled grassland plots to forest landscapes.",
        [
            "**WP8.1 — Local scale:** relate plant and ecosystem measurements to spectra in the Veluwe NutNet experiment.",
            "**WP8.2 — Regional scale:** study grassland and forest sites along the Veluwe nitrogen-deposition gradient.",
            "**WP8.3 — Continental scale:** connect EnMAP observations with the BETA-FOR beech-forest experiment in Germany.",
        ],
    ),
    9: (
        "Utrecht University",
        "Gerbrand Koren; Karin Rebel; Michiel van der Molen",
        "Use observations and the QUINCY vegetation model to quantify how drought, heat and nitrogen deposition affect carbon uptake and to explore future responses.",
        [
            "**WP9.1 — Veluwe calibration:** compare modelled carbon fluxes with tower, SIF and airborne measurements at Loobos and Speulderbos.",
            "**WP9.2 — European analysis:** test SIF and carbon-cycle responses across European flux-tower sites.",
            "**WP9.3 — Future scenarios:** model combined climate and nitrogen-deposition pressures.",
        ],
    ),
    10: (
        "Delft University of Technology",
        "Joris Timmermans; Mariana Belgiu; Yijian Zeng",
        "Build a Veluwe environmental digital twin that combines Earth observations and process models to monitor ecosystem state, forecast change and explore management scenarios.",
        [
            "**WP10.1 — Monitoring:** map ecosystem state variables across the Veluwe.",
            "**WP10.2 — Short-term forecasts:** assimilate new observations into the digital twin and assess uncertainty.",
            "**WP10.3 — Scenario exploration:** use geospatial foundation models to extend projections and interaction with the twin.",
        ],
    ),
    11: (
        "Wageningen University and University of Twente",
        "Lammert Kooistra; Roshanak Darvishzadeh",
        "Coordinate the consortium, keep the work packages connected and support networking and the use of project knowledge.",
        [
            "**WP11.1 — Project management:** coordinate delivery, finances, steering-committee decisions and cross-WP progress.",
            "**WP11.2 — Networking and knowledge use:** organise exchange, dissemination and collaboration across the consortium.",
        ],
    ),
}

PARTICIPANTS = {
    8: "Netherlands Institute of Ecology (NIOO-KNAW); Utrecht University; University of Twente; Wageningen University.",
    9: "Utrecht University; University of Twente; NIOO-KNAW; Wageningen University; Delft University of Technology.",
    10: "Delft University of Technology; University of Twente; Utrecht University; NIOO-KNAW.",
    11: "Wageningen University; University of Twente; all consortium institutions.",
}

renderer = mistune.create_markdown(escape=False, plugins=["table"])
for number, (host, supervisors, goal, tasks) in DATA.items():
    stem = f"wp{number:02d}"
    source = Path("quarto") / f"{stem}.qmd"
    published = Path("docs-quarto") / f"{stem}.html"
    current = source.read_text(encoding="utf-8")
    front, body = current.split("---\n", 2)[1:]
    participant_match = re.search(r"\*\*Participating institutions:\*\* (.+)", body)
    if not participant_match:
        raise ValueError(f"Missing participating institutions: {stem}")
    participants = PARTICIPANTS.get(number, participant_match.group(1))
    tail = body[body.index("## Research activities"):]
    subactivities = "## Subactivities in the proposal\n\n" + "\n".join(f"- {task}" for task in tasks) + "\n\n"
    tail = tail.replace("## Expected contribution", subactivities + "## Expected contribution", 1)
    new_body = (
        f"## Main goal\n\n{goal}\n\n"
        f"**Lead institution:** {host}  \n"
        f"**Supervisors:** {supervisors}\n\n"
        f"**Participating institutions:** {participants}\n\n"
        + tail
    )
    source.write_text("---\n" + front + "---\n\n" + new_body.strip() + "\n", encoding="utf-8")
    render_body = re.sub(r"```\{=html\}\s*\n(.*?)\n```", lambda match: match.group(1), new_body, flags=re.S)
    article_html = renderer(render_body).replace(".qmd", ".html")
    page = published.read_text(encoding="utf-8")
    start = page.index("</h1>", page.index("<article")) + len("</h1>")
    end = page.index("</article>", start)
    published.write_text(page[:start] + "\n" + article_html + page[end:], encoding="utf-8")
    print("Updated", stem)
