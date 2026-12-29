# STAT3005 Final Project — What explains life expectancy across 171 countries?

Zeinep Egemkul, Azamat Zhumanov, Diyar Shakenbayev

## Contents
```
data/raw/Life Expectancy Data.csv              original data, unchanged
data/clean/life_expectancy_2014_clean.csv      data used for modelling (created by the notebook)
data/DATA_DICTIONARY.md                        variables, units, types, source, cleaning rules
code/analysis.ipynb                            the whole analysis
code/requirements.txt                          Python packages
results/tables/   results/figures/             all tables and figures of the article (created by the notebook)
```

## Run the analysis

The complete project ZIP includes the original CSV. For a Git checkout, download [Life Expectancy (WHO)](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) and place the unmodified file at `data/raw/Life Expectancy Data.csv`. The raw CSV is excluded from version control.

From the project root, use Python 3.13 in a fresh virtual environment.

```sh
python -m pip install -r code/requirements.txt
cd code
jupyter notebook analysis.ipynb
```

Choose **Kernel → Restart & Run All**. Keep the notebook working directory set to `code`. The notebook writes the clean data, 19 result tables and six figures using seed 42. Small numerical differences may arise across library versions.

The portfolio edition was checked with Python 3.13.9, NumPy 2.4.6, pandas 3.0.3, SciPy 1.18.0, Matplotlib 3.11.0, statsmodels 0.14.6 and scikit-learn 1.7.2.

## Explore the results offline

Open `reports/Life-Expectancy-Map.html` directly in a browser. To rebuild it from the project root, run the following command.

```sh
python code/build_report.py
```

The builder uses only the Python standard library. It reads the clean CSV and the fitted coefficients in table 16, checks test RMSE and MAE against table 12, and embeds the country records and map in the HTML template. The map is specific to the paper’s 2014 sample, cutoff and final OLS specification. Update the assertions and captions if you change the study design.

The map paths in `code/map-shapes.json` come from Natural Earth’s [countries](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_countries.geojson) and [tiny countries](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_tiny_countries.geojson) layers. Names match the CSV. The map omits Antarctica. Approximate points supplement the island layer for Antigua and Barbuda, Cabo Verde, Grenada, Saint Lucia, Saint Vincent and the Grenadines, and Seychelles.

## Changing the analysis
All settings are in **Section 0** of the notebook: `SEED`, `TEST_SIZE`, `N_FOLDS`, `AM_THRESHOLD`, `CI_LEVEL`, `PAIR_R`,
`DROP_COLUMNS`. Change one value and run all cells again.

## Table and figure numbers
| Article | Notebook output |
|---|---|
| Table 1 | `t02_descriptives.csv` |
| Table 2 | `t03_baseline.csv` |
| Table 3 | `t05_variable_decisions.csv` (and `t04_effect_of_overlap.csv` in the text) |
| Table 4 | `t07_fixes.csv` (and `t06_curvature_tests.csv` in the text) |
| Table 5 | `t11_coefficients_penalized.csv` (and `t10_penalty_tuning.csv` in the text) |
| Table 6 | `t12_model_comparison.csv`, `t18_test_differences.csv` |
| Table 7 | `t16_final_model.csv` (and `t17_effects_in_years.csv` in the text) |
| Table 8 | `t19_sensitivity_without_hdi.csv` |
| Table 9 | `t15_prediction_example.csv` |
| Table 10 | `t14_pi_coverage.csv` |
| Figure 1 | `f01_data.png` |
| Figure 2 | `f02_partial_residuals.png` |
| Figure 3 | `f03_diagnostics.png` |
| Figure 4 | `f05_errors.png` |
| Figure 5 | `f06_prediction_intervals.png` |
| Figure A1 | `f04_coefficient_paths.png` |

Other outputs (`t01`, `t08`, `t09`, `t13`) are quoted in the text of the article.

Note: the Kaggle column `Income composition of resources` is renamed `HDI` in the clean data, because its values are the overall Human Development Index (see `data/DATA_DICTIONARY.md`).
