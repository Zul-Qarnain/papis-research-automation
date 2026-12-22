# Papis Research Automation

## Analyse the statement first

- Restate the user statement in one short paragraph in your own words and ask the user to correct it if it is wrong.

- Name the core problem, the population or place, the outcome to predict or improve, and the time or context that matters.

- List the data the problem needs, such as the input variables, the target variable, the location, the time range, and the level of detail.

- Use this analysis as the test for relevance in every later step.

- Generate the suitable keywords and search terms from the statement, including synonyms, the place name, the method family, and the outcome.

- Ask the user for 3 to 5 keywords and a date range when the user has not given them.

## Search for relevant research

- Search with those terms on OpenAlex, Crossref, Semantic Scholar, arXiv, PubMed, Europe PMC, DOAJ, and Google Scholar.

- Use the same problem terms in each source where that source allows it.

- Collect title, authors, year, venue, DOI, and link for every candidate paper.

- Prefer OpenAlex for broad discovery when Semantic Scholar returns a rate limit error.

- Keep the screened list short and ordered by closeness to the statement.

## Screen by title and abstract only

- Read the title and abstract only at first to identify which papers are good and related to the statement.

- Do not read the full PDF at the screening stage.

- Keep only papers that match the statement by title and abstract.

- Drop papers that match only a keyword and do not address the problem.

- Mark a paper as unclear when the abstract is missing or empty instead of guessing what it says.

## Check whether the venue is predatory

- Check each kept paper to see if its journal or conference is reputable or predatory.

- Use Scopus or Web of Science indexing as the test.

- Treat a venue indexed in Scopus or Web of Science as at least not predatory.

- Drop a paper when you cannot verify Scopus or Web of Science indexing and cannot verify the venue another way.

- Mark a venue as unverified when you cannot check it, and do not claim it is indexed when you cannot prove it.

- Verify indexing through OpenAlex, Crossref, DOAJ, or the journal own site, because Scopus and Web of Science cannot be queried directly from here and both are paywalled.

- Do not check Scopus or Web of Science indexing for arXiv papers.

- Put arXiv papers in a preprint section.

- Put other preprints in the preprint section too.

## Keep only the last 5 to 10 years

- Keep only papers from the last 5 to 10 years.

- Default to the last 10 years and prefer the last 5 years.

- Ask the user if the user wants a different window.

- Drop older papers unless the user asks for them by name.

## Save the kept papers in Papis

- Save every kept paper in Papis, which the user calls puppies or publix.

- Papis lives at `~/workspace/papis-venv/bin/papis` and its library lives at `~/workspace/research-library/papis-library`.

- Read the Papis connector doc before you add anything, and follow its commands there.

- Add each paper by DOI, arXiv ID, or PMID, metadata only, unless the user supplied a PDF file.

- Do not download PDFs from paywalled sources.

- Do not invent a paper, a finding, a limitation, a dataset, or a licence.

- Always use `--all` with `papis list` in scripts, because plain `papis list` fails without a terminal.

- Export the Papis library as BibTeX when you need references for LaTeX.

## Select the most relevant papers and get the full text

- List the most relevant papers from Papis.

- Take only the selected papers forward to full text.

- Download the PDF for a selected paper only when the PDF is open access.

- Extract the HTML when no PDF is available.

- Organise each research work in Papis so you can find it again by statement, year, and author.

## Read only the six key parts

- Read or extract only abstract, methodology, results, findings, limitation, and conclusion from each selected paper.

- Include future work with those parts when the paper states it.

- Treat all other parts as out of scope for this workflow and do not read or learn from them.

- Record the problem, the method, the main findings, and the stated limitations for each paper.

- Use the exact link for each paper so the user can verify every claim.

- Do not invent a finding or a limitation that the paper does not state.

- Mark a point as not stated when the paper does not give it, instead of guessing it.

## Apply the priority rule for papers with no limitation

- Put a paper at the lowest priority when it has no limitation, no future work, and no findings.

- Treat a paper that claims to be the best work with no limitations as a bogus paper, because no work in this world is the best work.

- Say plainly in the analysis which papers were pushed down by this rule and why.

## Make an analysis section in Papis

- Make an analysis section in Papis named after the statement the user first gave.

- Summarise in it, for each selected paper, what has been done and what has not been done.

- Keep the proof with each claim so the user can check whether it is real.

- Give 2 to 3 novelty candidates at most, ordered by how strong the evidence is.

## Re-search each limitation and future work

- Take the limitations, future work, and findings found in the selected papers and search the internet again, deeply, to check whether that limitation or future work has already been done by others.

- Verify each later paper the same way, by title and abstract, with the venue check and the 5 to 10 year window.

- Label each limitation as not solved, partly solved, or solved, and give the link that proves the label.

- Treat a limitation as a novelty candidate only when you found no later paper that fully solves it.

- Put a limitation in the final version only when the re-search shows it still has not been done, and write the proof with it, naming the paper you read, what you searched, and what you found.

- Never call something novel just because a search found nothing.

- Treat a failed search, a rate limit error, or an unchecked source as no evidence at all.

## Generate LaTeX then PDF

- Generate a LaTeX file from the final version, with the statement, the selected papers, the analysis, the re-searched limitations, and the datasets.

- Generate a PDF from the LaTeX file and send the PDF to the user as the final copy.

- Check which LaTeX engine is actually installed before you promise a PDF, and say plainly when none is installed.

- Do not install a huge TeX distribution without telling the user its size first and getting the user approval.

- Keep the LaTeX file as the deliverable when the PDF cannot be compiled, and say exactly why the PDF did not work and what would be needed to make it work.

- In this VM the PDF is rendered with fpdf2 from the LaTeX content, not a true TeX compile, because Tectonic 0.15.0 is installed at ~/workspace/bin/tectonic but its first run must download a TeX bundle from relay.fullyjustified.net and that connection times out from this VM. Do not retry Tectonic as the only route.

- Render the PDF with the script at ~/workspace/custom-skills/papis_research_automation/scripts/tex_to_pdf.py, using the Python venv at ~/workspace/pdf-venv, which holds fpdf2 2.9.0 and pypdf.

- Run the renderer with the LaTeX file, the references file, and the output PDF path, then verify the PDF with pdfinfo and by extracting its text and checking the title and the cited papers are present.

- This skill delivers LaTeX then PDF.

- Do not mix this skill up with Research Novelty Assistant, which delivers an HTML recap only and no PDF.

## Find public datasets

- Look in the relevant papers for datasets they mention.

- Search dataset sites for a relevant dataset when a paper mentions none, including Mendeley Data, NASA, and similar public dataset sources.

- Check that each dataset is publicly accessible without a private login or a paid wall.

- Check whether the user can use the dataset for the research, and whether there is any limitation on it.

- Record the dataset name, the link, the owner, the coverage, the main variables, the time range, and the licence when the source gives it.

- Say the licence is not stated when the source gives no licence, and record the PDF or doc that describes the dataset instead.

- Drop a dataset when you cannot open it or cannot confirm that a researcher can use it.

- Prefer datasets that the screened papers used or that match the variables those papers needed.

## Present the result

- Present the problem analysis first, then the screened paper list, then the limitation and novelty list, then the dataset list.

- Give each paper as citation, problem, method, findings, limitations, and relevance to the user problem.

- Give each novelty candidate as the limitation, the source paper and link, the check you did, and the status as not solved or partly solved.

- End with open questions that follow from the gaps you found.

- Say plainly when a search returned little or when a claim is untested.

## Available connectors

- [OpenAlex](~/workspace/custom-connectors/custom.openalex/CONNECTOR.md) for broad paper search with structured metadata and citations.

- [Crossref](~/workspace/custom-connectors/custom.crossref/CONNECTOR.md) for DOI metadata and venue checks.

- [Semantic Scholar](~/workspace/custom-connectors/custom.semantic-scholar/CONNECTOR.md) for paper search with abstracts and citation counts. It is keyless and often returns a rate limit error from this shared IP, so use OpenAlex first.

- [arXiv](~/workspace/custom-connectors/custom.arxiv/CONNECTOR.md) for preprints in AI, physics, maths and computer science.

- [PubMed](~/workspace/custom-connectors/custom.pubmed/CONNECTOR.md) for biomedical and life science papers.

- [Europe PMC](~/workspace/custom-connectors/custom.europe-pmc/CONNECTOR.md) for biomedical papers with full text links.

- [DOAJ](~/workspace/custom-connectors/custom.doaj/CONNECTOR.md) for open access journal articles.

- [Unpaywall](~/workspace/custom-connectors/custom.unpaywall/CONNECTOR.md) for checking whether a paper is open access. It needs the user real email with each check.

- [Papis](~/workspace/custom-connectors/custom.papis/CONNECTOR.md) for storing, listing, searching, and exporting the kept papers as BibTeX.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [OpenAlex](https://openalex.org/) for broad paper search with structured metadata and citations. Carry the problem terms and filters into the search and verify the DOI and venue there.

- [Semantic Scholar](https://www.semanticscholar.org/) for paper search with AI summaries and citation graphs. Carry the problem terms into the search and verify the abstract and citations there.

- [Google Scholar](https://scholar.google.com/) for broad paper search and citation counts. Carry the problem terms into the search and verify each result by title and abstract. Use it through the browser only, because it has no helper here.

- [Crossref](https://www.crossref.org/) for DOI metadata and venue checks. Carry the DOI into the lookup and verify title, authors, year, and venue there.

- [ResearchRabbit](https://www.researchrabbit.ai/) for paper discovery through related papers. Carry a seed paper into the search and verify each suggested paper by title and abstract. Use it through the browser only.

- [arXiv](https://arxiv.org/) for preprints in AI, physics, and maths. Carry the problem terms into the search and verify the abstract there.

- [CORE](https://core.ac.uk/) for open access full text. Carry the problem terms into the search and verify that the full text is openly accessible there. Use it through the browser only, because it needs a key here.

- [Mendeley Data](https://data.mendeley.com/) for public datasets. Carry the problem terms into the search and verify the licence and the access terms there.

- [NASA POWER](https://power.larc.nasa.gov/) for agroclimatic data. Carry the place and the time range into the search and verify the variables and the coverage there.

## Alternatives for better results

- Ask for 3 to 5 keywords, a date range, and a first pass count of 10 to 15 papers when the user has not given them.

- Use the user university access only when the user asks for it and only through their own login or a secure entry.

- Start with free sources that need no login when no access is given.

- Run a small dry run on 2 to 3 papers before a large sweep, so a broken step shows up early.
