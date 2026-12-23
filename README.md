# Improvement of "State of AI: An Empirical 100 Trillion Token Study with OpenRouter" (Aubakirova, Atallah, Clark, Summerville and Midha)

arXiv 2601.10088, version 1, January 2026.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper by
the census project, that computes the weekly share of tokens handled by open-weight models from the platform's public daily counts. It gives 22.8
percent for 3 to 30 November 2025, against about one-third in the text of the paper. Everything is in `improved/`. It holds none of the authors'
materials and no input data.

## Where to get the original materials

- **The paper**: https://arxiv.org/abs/2601.10088. The authors published no code and no data for it. Section 2 of the report lists the places searched.
- **The records of requests**: private, held by OpenRouter.
- **Daily counts by model** (public): `data/openrouter/rankings_daily_2025-01-01_2025-12-31.json` in the package
  https://doi.org/10.5281/zenodo.25441761 (CC BY 4.0). Source: OpenRouter (openrouter.ai/rankings), as of 26 November 2026. The tables in
  `improved/out/` are computed from these counts.
- **Second copy of the counts, and the platform's catalogue of models**: https://doi.org/10.6084/m9.figshare.35234470. Its page names no licence.
- **Lists of public repositories**: Hugging Face, saved by `improved/code/00_hf_lists.py`.

## Running

Python 3.11 with numpy and Pillow (PyMuPDF to take two figures out of the paper). From `improved/`, with the inputs in `inputs/` under the names
given in `improved/README.md`:

    python3 -I code/02_shares.py inputs/zenodo-25441761/rankings_daily_2025.json out/model_list.tsv out   # the main number
    python3 test/run_test.py                                                                              # made-up counts

The other steps are in `improved/README.md`. All of them take seconds.
