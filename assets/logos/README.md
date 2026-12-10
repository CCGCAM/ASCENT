# Institutional branding

NWO logo: extracted unchanged from the supplied GO 2025-2 call cover. The other assets have identified external sources (see `sources.json`) but could not be downloaded in the offline development environment. The website first tries a local file, then the referenced remote asset; when neither is available it displays the institution name without a broken image. Run `python scripts/fetch-logos.py` on a connected machine and check the actual files. Replace with official consortium-approved artwork before publication.

The VU logo reference is from Wikimedia Commons, credited to Vrije Universiteit Amsterdam under CC BY-SA 4.0: https://commons.wikimedia.org/wiki/File:VU_logo.png . Utrecht source: https://commons.wikimedia.org/wiki/File:Utrecht-univesrsity-logo.svg . TU Delft official branding: https://www.tudelft.nl/en/tu-delft-corporate-design . NLSA official logo: https://www.nlsa.nl/en/netherlands-space-agency-strenghtens-space-industry-in-the-netherlands/ . All marks remain the property of their respective institutions.

### White versions for dark funding footer
If approved reverse logos are supplied, save them as `nwo-white.svg` and `nlsa-white.svg` in this directory. The website first tries these files, then falls back to the original colour assets or accessible institution names. No unofficial recolouring is applied. ESA uses the original logo on the light FLEX section; place the approved ESA asset at `esa.svg`.
