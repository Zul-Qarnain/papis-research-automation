# Papis Research Automation

A Muse skill for automated literature review and research-gap verification.

Take a research statement, break it into search terms, screen papers by title and abstract only, check venues, save the kept papers in Papis, extract only the six key parts (abstract, methodology, results/findings, limitation, conclusion, future work), re-search each limitation, find public datasets, and deliver LaTeX then PDF.

## Install

1. Clone this repo into your Muse custom skills folder:

   ```bash
   git clone https://github.com/Zul-Qarnain/papis-research-automation ~/workspace/custom-skills/papis_research_automation
   ```

2. Prerequisites (the skill will check and set these up lightweight if missing):
   - Papis (reference manager) in a Python venv
   - fpdf2 + pypdf in a Python venv, for the LaTeX-to-PDF step when no TeX engine is available
   - Paper-search connectors are optional: if OpenAlex / Crossref / Semantic Scholar / arXiv / PubMed / Europe PMC / DOAJ / Unpaywall connectors are not set up, the skill uses their public websites or APIs instead.

## How to use

Say to Muse:

> Use Papis Research Automation to do a full literature review on [your research statement]

## Files

- `SKILL.md` — the full skill workflow
- `skill.yaml` — skill metadata
- `scripts/tex_to_pdf.py` — LaTeX-to-PDF renderer used by the skill

## Sources searched

OpenAlex, Crossref, Semantic Scholar, arXiv, PubMed, Europe PMC, DOAJ, and Google Scholar. Papers from the last 5–10 years are preferred. arXiv and other preprints go in a preprint section and are exempt from Scopus/Web of Science venue checks.
