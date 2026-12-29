# Data dictionary

## Source
- **Dataset:** Rajarshi, K. (2018). *Life Expectancy (WHO)* [Data set]. Kaggle.
- **URL:** https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who
- **Original sources:** WHO Global Health Observatory (health variables) and United Nations (economic variables), compiled by the Kaggle author.
- **Access date:** 15.10.2026
- **License:** Other (specified in description) — as shown in the "License" field of the Kaggle page. The underlying indicators come from WHO and UN public data.
- **Personal data:** none. Each row is a country-year, not a person.

## Files
| File | Content |
|---|---|
| `raw/Life Expectancy Data.csv` | Original file, unchanged: 2,938 rows (193 countries × 2000–2015), 22 columns |
| `clean/life_expectancy_2014_clean.csv` | File used for modelling: 171 countries in 2014, created by `code/analysis.ipynb` |

## Cleaning rules (all done in code, Section 1 of the notebook)
1. Column names: double and trailing spaces removed (e.g. `"thinness  1-19 years "` → `"thinness 1-19 years"`).
2. A value of 0 in `Income composition of resources` (130 rows in the raw file) or `Schooling` (28 rows) is impossible and is recoded as missing. `Income composition of resources` is then renamed `HDI` (see the note below the table).
3. Only year 2014 is kept (183 countries). Rows of the same country in nearby years are almost copies, so one year avoids dependent observations.
4. Three columns are not used: `Population` (41 missing in 2014), `GDP` (28 missing) and `Hepatitis B` (10 missing). With them only 131 countries are complete; without them, 171.
5. Countries with any remaining missing value are removed (12 countries).
6. New columns: `Developed` (dummy from `Status`), `log HIV/AIDS` (natural log of `HIV/AIDS`), `Set` (train/test label). In the notebook, `AM recording error` = 1 if `Adult Mortality` < 40 (implausible values, see the article).

## Variables in the clean file
| Variable | Meaning | Unit | Type | Role |
|---|---|---|---|---|
| Country | Country name | – | text | identifier |
| Year | Year of observation | year | integer | identifier (always 2014) |
| Status | Development status | Developed / Developing | category | source of `Developed` |
| Life expectancy | Life expectancy at birth | years | continuous | **outcome (Y)** |
| Adult Mortality | Probability of dying between 15 and 60, both sexes | deaths per 1,000 people | continuous | predictor |
| infant deaths | Infant deaths. Kaggle says per 1,000 population, but values (up to 957) look like counts; scale doubtful | count | count | predictor |
| Alcohol | Recorded alcohol consumption, age 15+ | litres of pure alcohol per capita | continuous | predictor |
| percentage expenditure | Health expenditure as % of GDP per capita (Kaggle description); values up to 19,480 do not fit a percentage, scale doubtful | % (doubtful) | continuous | predictor |
| Measles | Reported measles cases. Kaggle says per 1,000 population, but values are absolute numbers (e.g. China 52,628, the number reported to WHO) | number of reported cases | count | predictor |
| BMI | Average body-mass index of the population | kg/m² | continuous | predictor |
| under-five deaths | Deaths under age five. Kaggle says per 1,000 population, but values (up to 1,200) look like counts; scale doubtful | count | count | predictor |
| Polio | Polio (Pol3) immunization coverage of 1-year-olds | % | continuous | predictor |
| Total expenditure | Government health spending | % of total government spending | continuous | predictor |
| Diphtheria | DTP3 immunization coverage of 1-year-olds | % | continuous | predictor |
| HIV/AIDS | Deaths from HIV/AIDS, age 0–4 | per 1,000 live births | continuous | predictor (used as log) |
| thinness 1-19 years | Prevalence of thinness, age 10–19 | % | continuous | predictor |
| thinness 5-9 years | Prevalence of thinness, age 5–9 | % | continuous | predictor |
| HDI | Kaggle name: `Income composition of resources`. The values are the overall Human Development Index of UNDP (e.g. Norway 0.945, Kazakhstan 0.789), matching the UNDP HDI for 2013, one year before the outcome; not only its income part | index 0–1 | continuous | predictor |
| Schooling | Expected years of schooling | years | continuous | predictor |
| Developed | 1 = developed, 0 = developing (reference) | 0/1 | dummy | predictor |
| log HIV/AIDS | Natural logarithm of `HIV/AIDS` | log units | continuous | predictor |
| Set | Train or test set (random 75/25 split, seed 42, stratified by `Developed`) | train / test | category | split label |

**Note on the HDI.** The Kaggle description calls this column "Human Development Index in terms of income composition of resources", but its values equal the overall HDI published by UNDP, which combines a life-expectancy index, an education index and an income index. Because it partly contains life expectancy itself, the article does not interpret it as an income effect and reports the final model also without it.

## Known data problems (kept in the data, handled in the analysis)
- `Adult Mortality` below 40 per 1,000 for 27 countries (e.g. Kiribati 2, Kazakhstan 22): impossible values, flagged by an indicator.
- `Life expectancy` of 88–89 years for some European countries (e.g. Greece, Belgium): above official estimates.
- Some columns do not match their description in scale: `Measles` holds absolute numbers of cases, `infant deaths` and `under-five deaths` look like counts (up to 957 for infant deaths and 1,200 for under-five deaths), `percentage expenditure` goes up to 19,480, and `BMI` ranges from 2 to 77.
