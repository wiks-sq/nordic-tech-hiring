# Hur många tech-jobb finns inte på Platsbanken? (22 december 2026)

**150 av 199** öppna tech-jobb på 76 arbetsgivares egna karriärsidor i Sverige hittades inte på Platsbanken (75 %, 70–76 % med handkontrollens felmarginal).
Studien: https://hiring.marginnotes.me/reports/platsbanken-tech-2026/ · In English: https://hiring.marginnotes.me/reports/platsbanken-tech-2026/en/

Urvalet är arbetsgivare vars rekryteringssystem vi läser, inte hela Sverige. Konsult- och rekryteringsbolag ingår inte.
"Hittades inte" betyder inte att jobbet är hemligt eller att något är fel.

## Files
- `platsbanken-tech-sverige-2026-12-22.csv`: one row per role (employer, title, city, published, type, on Platsbanken or not, matching ad, read by hand or not).
- `numbers.json`: every figure in the study, including splits and error ranges.
- `hand_check_2026-12-22.json`: the corrections from the hand check (positions refer to `sample_2026-12-22.json`).
- `match_2026-12-22.json`: the roles and the automatic match before correction.
- `analyze.py` turns the three files above into the CSV and `numbers.json`; `fetch.py` and `candidates.py` made the snapshot and the reading sheets (they use the project's role collector, not included here).

## Method (short)
Roles: open tech roles in Sweden posted in the last 180 days, read 22 December 2026 from employers' public career systems. Platsbanken: all 46,031 open ads the same evening via JobTech (Arbetsförmedlingen's open data).
All 65 automatic matches were read by hand (17 were wrong) and a random 60 of the 134 without a match (1 was wrong). A match means the same role from the same employer, also under a legal name, a subsidiary or a recruiter naming them.
LinkedIn and other job sites were not checked. One snapshot, the week before Christmas.

## Citera / Cite
CC BY 4.0. Credit "Hiring in Europe" and link to the study.

If this is useful: https://buymeacoffee.com/wikssq

DOI: https://doi.org/10.5281/zenodo.25544186
