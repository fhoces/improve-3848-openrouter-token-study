# Improvement report: open-weight models' share of tokens on OpenRouter

| | |
|---|---|
| Study | State of AI: An Empirical 100 Trillion Token Study with OpenRouter |
| Authors | Malika Aubakirova, Alex Atallah, Chris Clark, Justin Summerville and Anjney Midha, 2026 |
| Version used | arXiv 2601.10088, version 1, 15 January 2026, https://arxiv.org/abs/2601.10088 |
| Census score before | 2 of 6: code and data not published |
| Census score after | 4 of 6: the code runs on public counts and does not give the published number; marks "our code", "stand-in data" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6, under the census project's improvement protocol; checked by a second agent |
| Cost | 5.17 dollars at API list prices: 2.94 for the searches, the code and its checks and 2.23 for the second check and this repository |

## 1. Summary
The study reports that open-weight models reached about one-third of the platform's tokens by late 2025, from private records and with no code. We wrote the code and ran it on the platform's public daily counts by model. It gives 22.8 percent for 3 to 30 November 2025, so the chain now runs and does not match the printed number.

The public counts name only the 50 largest models of each day. All others are one line with no names: 6.7 percent of the tokens in those four weeks, 5.7 percent from January to November 2025. That line is left out of the 22.8. With all of it closed the share is 21.3 percent, with all of it open-weight 28.0. Neither end reaches one-third.

The counts are the same quantity as the paper's: our weekly totals agree with the bars of its Figure 2 to 0.24 percent (median). Read from those bars, the paper's own open-weight share for the same four weeks is 23.1 percent, close to ours.

## 2. What the authors published
The paper and its figures as images. No code, no data. Searched on 23 December 2026: the platform's 40 public GitHub repositories and two GitHub searches (nothing of this study), DataCite, which covers Zenodo, figshare, openICPSR and Harvard Dataverse (no package of the authors), and Hugging Face (none). OSF was not asked, since it refuses scripts.

The platform offers daily counts by model through a data service that needs an account. The paper does not name it. The platform's terms forbid scripts that copy information from its site, so this work opened only its robots file and its terms. Two of its pages (the data page and the description of the data service) were read from copies the census had saved earlier. No account was made and no key was used.

## 3. What was improved
- A list of the 213 models in the counts, open-weight or closed, with a source for each (`out/model_list.tsv`).
- Code that computes the weekly shares, the main number, its bounds and its variants (`code/02_shares.py`).
- The curve of the paper's Figure 1 and the bars of its Figure 2, read from the images (`code/03_figure1.py`, `code/05_figure2.py`). The second was added by the second check and decides nothing.
- The rule for a match, written before the first share was computed. The model list was fixed before that too: its sha256 begins 82f89970be53, recorded at 08:19:43, and the first share was computed at 08:20:09.

## 4. How it was checked
- Two copies of the counts, downloaded by two different researchers on different days, are identical for 2025 (18,513 lines).
- The share code gives back known shares on made-up counts: all six tests passed.
- A second agent drew 25 models at random. For the 12 open-weight ones the public weight files are there today; for the 13 closed ones no public weights are listed. It also computed the main number again from the other copy of the counts with separate code: 22.8.
- The model list agrees with the platform's own catalogue for the 73 models that both hold.
- Main number: 22.8 percent against about 33.3. It misses the 4 percent band (32.0 to 34.7). The bounds, 21.3 and 28.0 percent, miss too.
- "One-third" prints no digits. The project's stricter rule asks for a result that rounds to the printed number when a wrong calculation would also pass the band. No wrong calculation tested falls in the band, and the result fails the band itself, so the stricter rule changes nothing here. A looser reading, nearer to one-third than to one-quarter or two-fifths, fails as well.
- One-third is reached only from mid July to the end of August 2025, with a highest week of 40.5 percent.
- Figure 2 of the paper (page 6) shows weekly tokens for closed, Chinese open-weight and other open-weight models. Over 47 weeks its open-weight share differs from ours by 1.0 point (median) and 2.5 at most, and lies between our two bounds in all 47. For the last four weeks it is 23.1 percent against our 22.8. Its totals match ours with free models in and every model counted. Two weeks are apart by 12 and 14 percent, because the public counts miss one day of each.
- Figure 1 (page 5) shows a lower share than Figure 2 in the summer: 32.8 against 41.4 percent in the week of 18 August. Its curve follows our series closely once free models are left out (correlation 0.97, median distance 1.2 points; 0.99 and 0.4 points for Chinese models). The paper does not say that the figure leaves them out. Its mean over the last four weeks, 22.85 percent, is near ours, 22.84, but the single weeks differ by up to 6.5 points.
- So the printed "approximately one-third" for late 2025 is above the last four weeks of both figures, 22.9 and 23.1 percent as read from the images. In Figure 2 the share is at or above one-third from mid July to the end of August.
- Fell short: the printed averages of the open-weight groups (13.0 percent Chinese, 13.7 other) are not met (16.2 and 9.4, from January). The bars of Figure 2, which start in November 2024, give 13.5 and 12.3.
- Fell short: for five makers in Table 1 our count is above the printed total although it covers less: Z.AI (2.02 against 1.18 trillion), Google (1.15 against 0.82), MiniMax (1.39 against 1.26), OpenAI (1.73 against 1.65) and TNG (1.14 against 1.13). We looked for an error of ours and found none: no line is counted twice, free and paid versions are separate lines, and the weekly totals match Figure 2.
  - Z.AI: likely because the paper does not count GLM 4.6 as open-weight. Without it our count is 1.14, below the printed total. Figure 3 does not name GLM 4.6 among its 15 largest open-weight models, where our counts put it tenth. Figure 2 also fits better without it from October. This is indirect evidence. The weights are public, so our list keeps the model as open-weight. Without it the main number would be 21.0.
  - OpenAI, MiniMax and TNG would fit a table closed some days before the end of November. This is a guess.
  - Google stays unexplained.

## 5. What it does not do
It does not re-run the authors' calculation: their records are private. It does not cover November and December 2024. It gives nothing for the United States, and the paper does not either. It covers one main output, not the results on tasks, regions, retention or prices.

## 6. Choices the paper does not state
All are in `out/choices.tsv`. The main ones: models outside the 50 largest of a day (6.7 percent of tokens in November 2025) are left out, with both bounds shown; "late 2025" is the last four weeks of the paper's window; free models are in; models under a cover name are closed. Eight models are doubtful; changing all eight leaves the main number as it is.

## 7. How to get the data
The counts belong to OpenRouter, which licenses them under CC BY 4.0. Source: OpenRouter (openrouter.ai/rankings), as of 26 November 2026. They were taken from the package https://doi.org/10.5281/zenodo.25441761 (CC BY 4.0) and compared with https://doi.org/10.6084/m9.figshare.35234470, whose page names no licence for the package itself. The tables in `out/` are computed from these counts: weekly sums, shares and totals by maker are ours. The request records are held by OpenRouter; its data page invites researchers to ask. The repository holds no data.

## 8. How to run it
Python 3.11, numpy 1.26 and Pillow 11.0. The commands are in `improved/README.md` and run from the folder `improved/`. They take seconds.

## 9. Files
- `improved/code/`: the six scripts.
- `improved/out/`: the model list with its sources, the weekly shares, the results, the readings of Figures 1 and 2, the checks and the choices.
- `improved/test/`: a test on made-up counts.
- `improved/inputs/SOURCES.tsv`: the address and sha256 of every input.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 4 of 6, does not change.
