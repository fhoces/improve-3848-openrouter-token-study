# Open-weight share of tokens on OpenRouter: code written from the paper

The study is "State of AI: An Empirical 100 Trillion Token Study with OpenRouter" (Aubakirova, Atallah, Clark, Summerville and Midha, arXiv 2601.10088, version 1). Its authors published no code and no data. This code computes the weekly share of tokens that open-weight models handle, from the platform's public daily counts. The full account is in [the report](../IMPROVEMENT-REPORT.md).

## Scripts (Python 3.11, numpy, Pillow; PyMuPDF to take the image out of the PDF)

| Script | What it does |
|---|---|
| `code/00_hf_lists.py <folder>` | saves the list of public repositories of 31 organisations on Hugging Face |
| `code/01_model_list.py <counts.json> <hf folder> <catalog.json> <out.tsv>` | says which of 213 models are open-weight, with a source each |
| `code/02_shares.py <counts.json> <model_list.tsv> <out folder>` | weekly shares, the main number, bounds and variants |
| `code/03_figure1.py <fig1.png> <weekly_shares.tsv> <out folder>` | reads the curve of Figure 1 and compares |
| `code/04_diagnostics.py <counts.json> <model_list.tsv> <figure1_against_ours.tsv>` | which variant follows the curve best |
| `code/05_figure2.py <fig2.png> <weekly_shares.tsv> <counts.json> <model_list.tsv> <out folder>` | reads the bars of Figure 2 and compares totals and shares (added by the second check) |
| `test/run_test.py` | runs the share code on made-up counts, passed or failed |

    python3 -I code/01_model_list.py inputs/zenodo-25441761/rankings_daily_2025.json inputs/hf inputs/figshare-35234470/catalog.json out/model_list.tsv
    python3 -I code/02_shares.py inputs/zenodo-25441761/rankings_daily_2025.json out/model_list.tsv out
    python3 -I code/03_figure1.py inputs/fig1.png out/weekly_shares.tsv out
    python3 -I code/04_diagnostics.py inputs/zenodo-25441761/rankings_daily_2025.json out/model_list.tsv out/figure1_against_ours.tsv
    python3 -I code/05_figure2.py inputs/fig2.png out/weekly_shares.tsv inputs/zenodo-25441761/rankings_daily_2025.json out/model_list.tsv out
    python3 test/run_test.py

## Inputs

- The counts: `rankings_daily_2025-01-01_2025-12-31.json` in the package https://doi.org/10.5281/zenodo.25441761 (CC BY 4.0), saved as `inputs/zenodo-25441761/rankings_daily_2025.json`. Source: OpenRouter (openrouter.ai/rankings), as of 26 November 2026. The tables in `out/` are computed from it. A second copy is in https://doi.org/10.6084/m9.figshare.35234470. The original is the platform's Datasets API, which needs a key.
- The platform's catalogue of models: in the figshare package, `data/raw/openrouter_catalog_pre_blinded_20261204T075904Z.json`, saved as `inputs/figshare-35234470/catalog.json`. The figshare item names no licence, so the last column that the code writes in `out/model_list.tsv`, the platform's weights address, is left out of the copy here.
- The lists of public repositories: made by `code/00_hf_lists.py inputs/hf`. A later run can differ.
- Figures 1 and 2: the images on pages 5 and 6 of https://arxiv.org/pdf/2601.10088v1, saved as `inputs/fig1.png` and `inputs/fig2.png`: `import fitz; d = fitz.open("paper.pdf"); open("inputs/fig1.png", "wb").write(d.extract_image(d[4].get_images()[0][0])["image"])`, and `d[5]` for Figure 2.
- `inputs/SOURCES.tsv` has every address and sha256.

The choices the paper does not settle are in `out/choices.tsv`, the checks in `out/checks.txt`.
