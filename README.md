# Life expectancy across 171 countries

**Zeinep Egemkul · Azamat Zhumanov · Diyar Shakenbayev**  
STAT3005 · Regression Analysis · Narxoz University

**How accurate is a country-level regression when the source data contain suspicious values?** In our 2014 sample, the six-predictor model had a test error of **2.90 years** overall. The error more than doubled for countries with unusually low recorded adult mortality, from **2.23 to 4.83 years** in root mean squared error (RMSE).

[Research paper](reports/research-paper.pdf) · [Analysis notebook](code/analysis.ipynb) · [Offline country map](reports/Life-Expectancy-Map.html) · [Reproduction guide](REPRODUCING.md)

Download the HTML file and open it in a browser. **Life expectancy** shows all 171 countries. **Test errors** shows only the 43 countries held out for evaluation. Select a country to see its reported value, model estimate and data-quality flag.

## Team contributions

| Author | Contribution | Paper sections |
|---|---|---|
| **Zeinep Egemkul** | Cleaned the data, identified which variables to retain to keep 171 countries in the sample, wrote the data dictionary, calculated descriptive statistics and fitted the baseline model. | 1, 2, 4.1 |
| **Azamat Zhumanov** | Checked for multicollinearity, selected predictors, tested the development indicator and interaction term, and tuned Ridge, Lasso and Elastic Net. | 3, 4.2, 4.4, 4.5 |
| **Diyar Shakenbayev** | Examined residuals and influential observations, flagged 27 unusually low adult mortality values, evaluated test predictions and prediction intervals, and refitted the model without the Human Development Index (HDI). | 4.3, 4.6, 4.7 |

All three authors ran the notebook from scratch, reviewed the code and paper, and agreed on the final model, interpretation and limitations in sections 5 and 6. See Appendix C of the [research paper](reports/research-paper.pdf) for individual contributions and Appendix D for the AI-use statement.

## Choosing a model

We used 128 countries for training and held out 43, stratifying by the dataset’s development category. We compared seven specifications using three repetitions of five-fold cross-validation (CV). Each training fold repeated variable selection or penalty tuning where applicable. All error measures below are in years. Lower is better.

| Model | Predictors | CV RMSE | Test RMSE | Test MAE |
|---|---:|---:|---:|---:|
| HDI alone | 1 | 3.687 | 4.091 | 3.259 |
| Ordinary least squares (OLS), full | 17 | 3.134 | 2.864 | 2.166 |
| Selected OLS | 5 | 3.275 | 2.988 | 2.244 |
| **Selected OLS with mortality flag** | 6 | **2.804** | 2.898 | 2.194 |
| **Ridge** | 17 | 2.932 | **2.772** | **2.091** |
| Lasso | 17 | 2.883 | 2.824 | 2.120 |
| Elastic Net | 17 | 2.888 | 2.811 | 2.111 |

**Ridge achieved the lowest test RMSE.** Its advantage over the selected OLS model was 0.126 years. The [paired bootstrap interval](results/tables/t18_test_differences.csv) for Ridge minus OLS ran from −0.278 to +0.017 years, so the ranking could change with a different sample. We chose the six-predictor model for interpretation because it was compact and had the lowest CV error.

![Training, cross-validation and test errors for seven regression models](results/figures/f05_errors.png)

## Where uncertainty matters

We flagged adult mortality values below 40 per 1,000 as possible recording issues. The indicator lets the model estimate a separate intercept for those observations. The original values remain unchanged.

| Test group | Countries | RMSE, years | Within 95% prediction interval |
|---|---:|---:|---:|
| Unflagged | 35 | 2.23 | 34 of 35 |
| Flagged | 8 | 4.83 | 6 of 8 |
| Overall | 43 | 2.90 | 40 of 43 |

Overall coverage was 93%. Two of the three misses came from the small flagged group. With only eight observations in that group, its coverage estimate is imprecise.

![Country-level predictions and 95% prediction intervals with three misses marked in red](results/figures/f06_prediction_intervals.png)

## How much did HDI matter?

We treated the column labelled `Income composition of resources` as a proxy for the previous year’s HDI based on the [values in the dataset](data/DATA_DICTIONARY.md). [UNDP includes life expectancy in HDI](https://hdr.undp.org/data-center/human-development-index), so part of the model’s accuracy may come from information closely related to the outcome.

Removing HDI increased test RMSE from **2.90 to 3.93 years**. Using schooling in its place brought the error down to **3.08 years**. The [sensitivity analysis](results/tables/t19_sensitivity_without_hdi.csv) shows how much accuracy we retained without that overlap.

This study compares countries in one year. The estimates describe associations. They cannot establish causal effects or predict how life expectancy will change over time. Some reported outcomes also appear implausible, so the map displays the study data as recorded.

## Sources and supporting materials

The interactive map is a companion to the paper.

- [Life Expectancy (WHO) on Kaggle](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) · 2,938 country-year records, filtered to 2014 and 171 complete observations.
- [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) · public-domain 1:110m country polygons and small-country points. The map uses simplified projected paths and approximate markers for small states.
- [Model comparison](results/tables/t12_model_comparison.csv) · [Coefficients and HC3 standard errors](results/tables/t16_final_model.csv) · [Subgroup errors](results/tables/t13_test_by_group.csv) · [Interval coverage](results/tables/t14_pi_coverage.csv)
