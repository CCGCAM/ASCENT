from pathlib import Path
import re


AFFILIATIONS = {
    1: "Dainius Masiliūnas (Wageningen University); Nandika Tsendbazar (Wageningen University)",
    2: "Christiaan van der Tol (University of Twente); Michiel van der Molen (Wageningen University); Karin Rebel (Utrecht University)",
    3: "Marco Visser (Leiden University); Bastiaan van Diedenhoven (SRON)",
    4: "Roshanak Darvishzadeh (University of Twente); Haidi Abdullah (University of Twente); Stefan Dekker (NIOO-KNAW and Utrecht University)",
    5: "Carlos L. Camino González (Wageningen University); Christiaan van der Tol (University of Twente); Lammert Kooistra (Wageningen University)",
    6: "Folkert Boersma (Wageningen University); Gerbrand Koren (Utrecht University); Christiaan van der Tol (University of Twente)",
    7: "Sander Houweling (Vrije Universiteit Amsterdam and SRON); Thomas Janssen (Wageningen University); Bor-Ting Jong (Vrije Universiteit Amsterdam)",
    8: "Ciska Veen (NIOO-KNAW and Wageningen University); Stefan Dekker (NIOO-KNAW and Utrecht University); Benjamin Delory (Utrecht University)",
    9: "Gerbrand Koren (Utrecht University); Karin Rebel (Utrecht University); Michiel van der Molen (Wageningen University)",
    10: "Joris Timmermans (Delft University of Technology); Mariana Belgiu (University of Twente); Yijian Zeng (University of Twente)",
    11: "Lammert Kooistra (Wageningen University); Roshanak Darvishzadeh (University of Twente)",
}

for number, people in AFFILIATIONS.items():
    stem = f"wp{number:02d}"
    source = Path("quarto") / f"{stem}.qmd"
    published = Path("docs-quarto") / f"{stem}.html"
    label = "Coordination" if number == 11 else "Supervisors (proposal affiliations)"

    qmd = source.read_text(encoding="utf-8")
    qmd, n1 = re.subn(r"\*\*Lead institution:\*\*", "**Host institution:**", qmd, count=1)
    qmd, n2 = re.subn(r"\*\*Supervisors:\*\*[^\n]*", f"**{label}:** {people}", qmd, count=1)
    if (n1, n2) != (1, 1):
        raise ValueError(f"Missing source labels: {stem}")
    source.write_text(qmd, encoding="utf-8")

    html = published.read_text(encoding="utf-8")
    html, n1 = re.subn(r"<strong>Lead institution:</strong>", "<strong>Host institution:</strong>", html, count=1)
    html, n2 = re.subn(
        r"<strong>Supervisors:</strong>[^<]*",
        f"<strong>{label}:</strong> {people}",
        html,
        count=1,
    )
    if (n1, n2) != (1, 1):
        raise ValueError(f"Missing published labels: {stem}")
    published.write_text(html, encoding="utf-8")
    print("Corrected", stem)
