# Workforce Pell Opportunity Score: Predicting High-Impact Short-Term Programs (with Sage Road Solutions)

A Break Through Tech AI Studio project with **Sage Road Solutions** that scores 26,678 U.S. undergraduate certificate programs on how well they line up with the new **Workforce Pell** grant rules, using public education and labor-market data, an explainable machine-learning model and an interactive dashboard.

---

### 👥 **Team Members**

| Name | GitHub Handle | Contribution |
|---|---|---|
| Cassandra Hinds | @Cassandra-Hinds | O\*NET and CIP–SOC crosswalk data collection; designed and built the interactive dashboard and connected it to the model output |
| Lynntram Nguyen | @lynntram | IPEDS data collection and cleaning (including the 2023 program-price update); College Scorecard + PSEO + IPEDS merge; data validation checks ; LightGBM/XGBoost models |
| Andrew Lin | @Andrewlin77 | PSEO cleaning; CIP–SOC merge into the full dataset; feature engineering and feature dictionary; shared train/test split; model reruns and model comparison |
| Carly Quach | @carlyquachh | College Scorecard cleaning; CS + PSEO merge; ETPL cleaning and merge (local earnings index and earnings label); logistic regression ; Opportunity Score |
| Cindy Ambriz | @cambriz05 | BLS cleaning; BLS + OEWS + O\*NET merge; cleaning of the full merged dataset; CatBoost modeling and tuning |

---

## 🎯 **Project Highlights**

- Built a **26,678-program dataset** that links seven public sources (College Scorecard, PSEO, IPEDS, BLS OEWS, O\*NET, the CIP–SOC crosswalk and ETPL) at the school + program level.
- Trained an earnings model that predicts whether a program's graduates clear Workforce Pell's earnings bar. **LightGBM reached ROC-AUC 0.969 and F1 0.957 on 1,405 held-out programs from 437 schools it never saw**, against 0.500 for a "guess pass" baseline and 0.957 for logistic regression.
- Combined the model with completion, job placement and labor-market demand into a **0–100 Opportunity Score** for every program, with a confidence level, a tier and a plain-language explanation of its top drivers (SHAP).
- Checked the results for **leakage and fairness**: grouped every split by school, removed 10 columns that leaked the label or its data source, and reported results by school type and label source.
- Delivered an **interactive dashboard** for colleges, workforce agencies and policymakers to explore scores by state, institution and program.

---

## 👩🏽‍💻 **Setup and Installation**

### Repository structure

```
├── data/
│   ├── raw/                  # Original downloads, one folder per source (see Data Exploration)
│   ├── processed/            # Cleaned datasets per source, plus Full_Merge_Cleaned.csv
│   │   └── model/            # Model-ready data: model_features.csv, feature_dictionary.csv
│   └── merges/               # Intermediate merged datasets
├── notebooks/
│   ├── individual/           # Cleaning and EDA for each source (BLS, CS, ETPL, IPEDS, OEWS, ONET, PSEO)
│   ├── merges/               # Merge notebooks (CS+PSEO+IPEDS, BLS+O*NET, Full_Merge cleaning)
│   ├── all_data_merged*.ipynb# Adds the CIP-SOC crosswalk (BLS/O*NET) and ETPL to the main dataset
│   ├── modeling/             # Feature engineering, models, model comparison, Opportunity Score
│   └── dashboard/            # Dashboard notebook, its data file and the standalone HTML dashboard
├── models/                   # Saved models, predictions, CV/test results and the Opportunity Scores
├── reports/                  # make_readme_figures.py and the figures used in this README
├── requirements.txt
└── LICENSE
```

### Run it yourself

1. **Clone the repository**
   ```bash
   git clone https://github.com/Break-Through-Tech/Sage-Road-Solutions-1A-workforce-pell-opportunity-score.git
   cd Sage-Road-Solutions-1A-workforce-pell-opportunity-score
   ```
2. **Create an environment and install dependencies** (Python 3.12)
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. **Get the data.** Everything is in `data/raw/` except the 3 GB PSEO employment file, which is too large for GitHub. The repo includes the certificate-only extract (`data/raw/PSEO/pseof_certificates_2025.csv`) that the cleaning notebook uses, so you don't need the full file. To rebuild it, download `pseof_all_2025.csv` from the [Census PSEO page](https://lehd.ces.census.gov/data/pseo_experimental.html) into `data/raw/PSEO/`.
4. **Explore the results without retraining.** All processed data, saved models and scores are committed:
   - `notebooks/modeling/model_comparison.ipynb`: compares all models on the held-out test set
   - `models/opportunity_score/opportunity_scores.csv`: the final score for every program
   - `notebooks/dashboard/dashboard-DON'T-EDIT.html`: open in a browser to use the dashboard
5. **Reproduce the pipeline** by running the notebooks in this order (each one reads the previous step's output):

   | Step | Notebook(s) | Output |
   |---|---|---|
   | 1. Clean each source | `notebooks/individual/*/` | `data/processed/<source>/` |
   | 2. Merge sources | `notebooks/merges/CS_PSEO_IPEDS_Merging/`, `notebooks/merges/BLS_O-NET_Merging/`, then `notebooks/all_data_merged.ipynb` and `notebooks/all_data_merged_ETPL.ipynb` | `data/merges/CS_PSEO_IPEDS_BLS_ETPL_merged.csv` |
   | 3. Clean the full merge | `notebooks/merges/Full_Merge/Full_Merge_Cleaning.ipynb` | `data/processed/Full_Merge_Cleaned.csv` |
   | 4. Feature engineering | `notebooks/modeling/Feature_Engineering.ipynb` | `data/processed/model/model_features.csv`, `feature_dictionary.csv` |
   | 5. Train models | `modeling/logistic_regression/lr_baseline.ipynb`, `lr_tuning.ipynb`, `modeling/catboost/catboost.ipynb`, `modeling/lgbm_xgboost/gbm.ipynb` (Part 1) | `models/<model>/` |
   | 6. Compare models | `notebooks/modeling/model_comparison.ipynb` | Tables and ROC curves |
   | 7. Opportunity Score | `notebooks/modeling/lgbm_xgboost/gbm.ipynb` (Part 2) | `models/opportunity_score/` |
   | 8. Dashboard | `notebooks/dashboard/dasboard.ipynb` (run with `notebooks/dashboard` as the working directory) | `dashboard_data.json`, dashboard |
   | 9. README figures | `python reports/make_readme_figures.py` | `reports/figures/` |

   Notebooks use relative paths, so open them from their own folder (for example, launch Jupyter from the repository root and open the notebook in place). The CatBoost search takes about 25 minutes; everything else runs in a few minutes.

---

## 🏗️ **Project Overview**

**Break Through Tech AI Studio.** This project was completed through the Break Through Tech AI Program's AI Studio, where student teams work on a real machine-learning problem for a host company. Our host is **Sage Road Solutions**, with Challenge Advisor Beth Davis.

**The problem.** Starting in July 2026, **Workforce Pell** lets federal Pell Grants pay for short-term job-training programs (150–599 clock hours, 8–15 weeks). A program qualifies only if it meets several rules: graduates' earnings must exceed 150% of the poverty line by more than the program's cost (the *value-added earnings* test), at least 70% of students must finish and 70% must find jobs, and it must train for high-wage or in-demand occupations. No public dataset says which programs qualify, and the data that bears on each rule is scattered across agencies.

**Objective and scope.** Estimate, for every undergraduate certificate program in College Scorecard, how well it lines up with these rules, and explain why:
- **In scope:** 26,678 certificate programs at 3,075 schools; an earnings model for the value-added earnings floor; completion, placement and labor-market demand from public data; a combined, explainable Opportunity Score; an interactive dashboard.
- **Out of scope:** official eligibility decisions. Some rules (program offered for at least a year, state approval, 75% of instruction delivered by the school) aren't in any public dataset, and the score is a planning estimate.

**Why it matters.** Colleges deciding which short programs to build or expand, workforce boards approving programs, and policymakers funding them all face the same question: *which programs are likely to pay off for students?* The score gives them a consistent, data-driven starting point, flags programs that likely fall short (for example, fields whose graduates rarely clear the earnings bar), and shows where data is too thin to judge.

---

## 📊 **Data Exploration**

### Datasets

| Source | What it provides | Level | Size used |
|---|---|---|---|
| [College Scorecard](https://collegescorecard.ed.gov/data/) (Field of Study + Institution) | The list of certificate programs; graduates' median earnings 1 and 5 years out; school characteristics (cost, Pell share, completion) | School × 4-digit CIP | 26,678 certificate programs |
| [PSEO](https://lehd.ces.census.gov/data/pseo_experimental.html) (Census, 2025 release) | Graduate earnings and employment for participating states | School × CIP × certificate length | 18,826 programs, 29 states |
| [IPEDS](https://nces.ed.gov/ipeds/) (2023) | School type, level, location, academic-year and program prices | School (+ largest programs) | 5,978 schools |
| [BLS OEWS](https://www.bls.gov/oes/) (2025) | Employment and median wages by occupation and industry | Occupation × industry | 37,799 occupation–industry rows |
| [O\*NET](https://www.onetcenter.org/database.html) Technology Skills | Software skills, "hot technology" and in-demand flags per occupation | Occupation | 779,850 rows → 785 occupations |
| [NCES CIP–SOC crosswalk](https://nces.ed.gov/ipeds/cipcode/resources.aspx?y=56) (2020) | Links fields of study (CIP) to occupations (SOC) | CIP × SOC | 6,097 links |
| [ETPL](https://www.trainingproviderresults.gov/) (Dept. of Labor) | Program-level completion, 2nd-quarter employment, earnings, length and tuition for WIOA-eligible programs | Training program | 77,085 programs |

All files are CSV. The final cleaned dataset (`data/processed/Full_Merge_Cleaned.csv`) has **26,678 rows (one per school + 4-digit CIP certificate program) and 245 columns**.

### Preprocessing, cleaning and assumptions

- **Joining education to jobs.** Programs (CIP codes) link to occupations (SOC codes) through the NCES crosswalk. Each program gets employment-weighted wages and job counts across its linked occupations. Postsecondary-teacher and manager occupations are excluded from the entry-level wage, because they need more than a certificate and inflate wages (massage therapy also links to Health Specialties Teachers at $127k).
- **Matching ETPL.** ETPL has no college ID, so programs were matched on a cleaned school name + state + CIP. Only about 7–8% of programs match directly, so field-level ETPL medians (state if available, otherwise national) are used as benchmarks.
- **The label** (`vae_positive_local`, 7,024 labeled programs): 1 if a program's year-1 earnings, adjusted for local wage levels, exceed **$23,475** (150% of the 2025 poverty line). Earnings come from College Scorecard, falling back to PSEO. The local adjustment uses an ETPL-based earnings index in place of the official BEA price parities, which aren't in our data.
- **Missing values aren't guessed blindly.** Suppressed values (small programs) were left blank or filled with flags marking them (`*_was_missing`), because missingness itself carries information (small, rural programs are suppressed most often).
- **Feature engineering** (`Feature_Engineering.ipynb`, following the team's review of 245 columns) removed constants, exact copies, near-duplicates, leakage (anything calculated from the target earnings) and fairness-only columns (race/ethnicity shares and minority-serving flags), turned one-hot columns back into single categories, treated CIP codes as categories rather than numbers, and added field-level features (entry-level wage, expected value-added earnings, cost-to-wage ratios). Result: **121 features**, recorded in `feature_dictionary.csv`.
- **Team decisions:** 5- and 10-year PSEO earnings were dropped (they track year 1 closely: correlation 0.85); IPEDS 2023 is used so programs have at least a year of history.

### EDA insights

![Label coverage and pass rate by school type](reports/figures/eda_labels_by_school_type.png)

*Labeled programs aren't a random sample. 63% of for-profit programs have earnings data, against 19% of public and non-profit programs, so for-profits make up 39% of labeled programs but only 16% of all programs. They also pass the earnings bar far less often (57% vs. 94% for public programs). Every result is therefore reported by school type.*

![Graduate earnings by field](reports/figures/eda_earnings_by_field.png)

*The field of study largely decides earnings. Among the 12 most common certificate fields, cosmetology and massage therapy graduates earn a median below the $23,475 bar (dashed line), while practical nursing, criminal justice and the trades clear it comfortably. Field-level features ended up as the model's strongest predictors.*

Other findings:
- **78% of labeled programs pass** the earnings bar, so accuracy is misleading: always guessing "pass" is already 78% accurate. We focus on ROC-AUC, F1 and errors per class.
- **The two earnings sources disagree.** Programs labeled from PSEO pass 98.4% of the time against 68.8% for College Scorecard (98.5% vs. 86.8% among public schools alone). PSEO covers mostly public colleges in participating states.
- **First-year earnings predict later earnings.** Program-level year-1 and year-5 earnings correlate at 0.88, so programs that start low stay low; year 1 is a reasonable stand-in for the 3-year window in the law.
- **Graduates earn well below the typical wage in their target occupations in year 1.** The gap ranges from about 90% of the occupation wage for practical nursing to about 35% for massage therapy, so occupation wages alone would overrate some programs.

---

## 🧠 **Model Development**

### Approach

The rules are combined in two stages:
1. **An earnings model** predicts the probability that a program clears the earnings bar. Earnings is the rule with the most program-level data (7,024 labels vs. about 1,900 programs with their own placement rate), and a program that fails it can't qualify at any price.
2. **The Opportunity Score** combines that probability with completion, placement and demand, taken directly from the data rather than predicted (Results section).

### Models and why

| Model | Why we tried it |
|---|---|
| "Always meets" (dummy) | The bar any real model has to beat |
| Logistic regression + TF-IDF | Simple, fast and explainable through coefficients; TF-IDF adds the text of the field name and related job titles |
| Logistic regression, tuned | Removes overlapping features, drops class weights for calibrated probabilities and picks the decision threshold in nested cross-validation |
| CatBoost | Gradient-boosted trees with native handling of categorical features (`cipcode` has 360 values) |
| LightGBM / XGBoost | Gradient-boosted trees that handle missing values natively, capture non-linear effects (field × location) and work with SHAP explanations |

### Training setup

- **Split, grouped by school:** 80% of labeled programs for training (5,619 programs, 1,642 schools) and **20% held out for testing (1,405 programs from 437 different schools)**, stratified on the label. No school appears on both sides, so the model is always judged on schools it hasn't seen. The `split` and `cv_fold` columns are saved in `model_features.csv`, so every model uses the same rows.
- **Tuning:** 5-fold cross-validation on the training rows using the shared folds. Logistic regression uses a grid search over regularization and TF-IDF settings, with nested CV; CatBoost and LightGBM/XGBoost use a 30-draw randomized search scored on ROC-AUC.
- **Preprocessing inside each pipeline** (fit on training folds only): one-hot encoding, median filling, `log1p` and scaling for logistic regression; ordinal and cross-fitted target encoding for LightGBM/XGBoost; native categories for CatBoost.
- **Class imbalance (78/22):** class weights (`class_weight="balanced"` / `scale_pos_weight`) instead of resampling. Probabilities are then **isotonically calibrated** before they enter the score.
- **Leakage checks:** no single feature predicts the label above ROC-AUC 0.90 on its own (the highest is the field's national earnings at 0.887). The final LightGBM also excludes the 10 program-level ETPL columns and the PSEO-match flag, which mostly marked where a label came from. That changed test ROC-AUC by only 0.002 (0.971 → 0.969).
- **Metrics:** ROC-AUC (ranking), F1, precision and recall, plus out-of-fold errors and recall by school type.

### Code highlights

| File | What it does |
|---|---|
| `notebooks/all_data_merged.ipynb` | Links programs to occupations through the CIP–SOC crosswalk; `wavg()` computes employment-weighted wages and job counts per field |
| `notebooks/all_data_merged_ETPL.ipynb` | Adds ETPL benchmarks; builds the local earnings index, `earnings_1yr_local_adj` and the `vae_positive_local` label |
| `notebooks/merges/Full_Merge/Full_Merge_Cleaning.ipynb` | Checks types, duplicates, invalid values and identifier consistency; standardizes column names |
| `notebooks/modeling/Feature_Engineering.ipynb` | Drops leakage and duplicate columns, rebuilds categories, engineers features, creates the school-grouped `split` / `cv_fold`, writes `model_features.csv` and `feature_dictionary.csv` |
| `data/processed/model/feature_dictionary.csv` | Each feature's score part, source, type (categorical / numeric), suggested encoding and % missing; model notebooks read their feature lists from it |
| `notebooks/modeling/logistic_regression/lr_baseline.ipynb`, `lr_tuning.ipynb` | `make_lr_pipeline()` / `make_tuned_pipeline()` build TF-IDF + numeric + one-hot pipelines; `pick_threshold()` chooses the cutoff inside nested CV |
| `notebooks/modeling/catboost/catboost.ipynb` | CatBoost with native categoricals, randomized search, a label-construction audit and held-out test |
| `notebooks/modeling/lgbm_xgboost/gbm.ipynb` | **Part 1:** data validation, leakage rules (`LEAKAGE_RULES`), XGBoost vs. LightGBM, SHAP and fairness tables. **Part 2:** calibration, `best_of()` source selection, `combine()` percentile scoring, tiers, confidence and `explain()` one-line explanations |
| `notebooks/modeling/model_comparison.ipynb` | Recomputes every metric from saved predictions on the same test set: test vs. CV, recall by school type, calibration, before vs. after feature engineering |
| `notebooks/dashboard/dasboard.ipynb` | Converts `opportunity_scores.csv` into `dashboard_data.json` and renders the dashboard |

---

## 📈 **Results & Key Findings**

### Earnings model: held-out test set (1,405 programs, 437 unseen schools)

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Always "meets" (baseline) | 0.784 | 0.784 | 1.000 | 0.879 | 0.500 |
| Logistic regression + TF-IDF | 0.893 | 0.974 | 0.887 | 0.929 | 0.957 |
| Logistic regression, tuned | 0.913 | 0.941 | 0.948 | 0.945 | 0.961 |
| CatBoost | 0.932 | 0.967 | 0.946 | 0.956 | 0.970 |
| **LightGBM (final, 111 features)** | **0.934** | **0.966** | **0.949** | **0.957** | **0.969** |

![ROC curves on the held-out test set](reports/figures/results_roc_test.png)

*All models beat the baseline by a wide margin. The tree models (CatBoost and LightGBM) tie and beat logistic regression, mostly by missing fewer good programs (recall 0.95 vs. 0.89). LightGBM was chosen because it trains in seconds rather than about 25 minutes. The curves use each model's saved predictions; the LightGBM curve is from the run before the 10-column leakage fix (AUC 0.971 vs. 0.969 after).*

- **The models generalize.** Every model scores as well as or better on the test set than in cross-validation (LightGBM CV ROC-AUC 0.950 vs. test 0.969), so the results hold for schools the models never saw.
- **Fairness by school type improved over the baseline.** Logistic regression missed about 1 in 4 good for-profit programs (recall 0.75); LightGBM misses about 1 in 8 (0.875). Non-profit results are the least reliable (226 training programs, ROC-AUC 0.875).
- **Calibration:** isotonic calibration lowered LightGBM's test Brier score from 0.053 to 0.051 without changing ranking, so a predicted 0.9 means about 90% of such programs pass.

![SHAP summary of the earnings model](reports/figures/results_shap_summary.png)

*What drives the earnings model (SHAP, LightGBM). Each dot is a program; dots to the right push toward "meets." The field's national earnings and the field itself (`cipcode`) dominate. A higher Pell share, higher tuition relative to wages and a higher local wage level push toward "does not meet." The local-wage effect is built into the label, which divides earnings by that index.*

### Opportunity Score

| Part | Weight | Measure | Source (most specific first) |
|---|---|---|---|
| Earnings | 40% | Calibrated LightGBM probability of clearing the earnings bar | Model |
| Completion | 20% | Completion rate (rule: 70%) | Program's ETPL rate → school completion rate → ETPL field median |
| Placement | 20% | 2nd-quarter employment rate (rule: 70%) | Program's ETPL rate → ETPL field median |
| Demand | 20% | Wages and number of jobs in linked occupations | BLS / O\*NET via the crosswalk |

Each part becomes a percentile among all programs, and the score is the weighted average (0–100). A part with no data has its weight spread over the others. Tiers: **High** ≥ 75, **Medium** 50–74, **Low** < 50, and **Not enough data** if fewer than 3 parts exist. Every program also gets a confidence level (High / Medium / Low, depending on how much is real program data), each part's source, and a one-line explanation with the model's top 3 reasons.

| Tier | Programs | | Confidence | Programs |
|---|---|---|---|---|
| High | 1,643 | | High | 872 |
| Medium | 10,583 | | Medium | 7,180 |
| Low | 12,127 | | Low | 18,626 |
| Not enough data | 2,325 | | | |

![Opportunity Score tier by school type](reports/figures/results_tiers_by_school_type.png)

*For-profit programs score lowest (72% Low, under 1% High), largely because they fail the earnings test more often (57% pass vs. 93% for public). Non-profits have the most "Not enough data" (29%), because their programs often lack completion or placement data.*

**Checks on the score:**
- **It lines up with earnings outcomes:** on the test set, 62% of Low-tier programs pass the earnings test, against 99% of Medium and 100% of High.
- **Rankings are stable to the weights:** equal or earnings-heavy weights keep rank correlation around 0.95, and about 80% of the top 10% stay there. Earnings alone would change the ranking a lot (rank correlation 0.80, 44% top-10% overlap), which is why the score combines all four parts.
- **Earnings doesn't stand in for the other rules:** among the 1,768 programs with their own ETPL completion and placement data, those likelier to clear the earnings bar were *not* likelier to meet both 70% rules. The completion and placement parts therefore add information the earnings model doesn't have.

---

## 💬 **Discussion and Reflection**

**What worked**
- **Grouping every split by school.** A random split would put a school's other programs in training and inflate scores. Grouping made the test set a fair check, and test scores matched or beat CV for every model.
- **One shared feature file, dictionary and split.** Once every model read `model_features.csv` with the same `split` / `cv_fold`, the models could be compared directly. Before that, each notebook kept its own drop list and folds.
- **Gradient-boosted trees.** They handled the many missing values and the field × location interactions better than logistic regression, especially for recall.
- **Explaining every score.** SHAP reasons and a `source` for each part make it clear whether a score rests on a program's own data or on field averages.

**What didn't, and why**
- **TF-IDF text added almost nothing** (+0.001 F1). The field name and job titles describe the field, which the engineered field features already capture.
- **An early threshold-based draft of the score was too lenient.** It put 88% of programs in the top tier, because most programs clear the 70% and demand bars as we can measure them. Percentile scaling spreads programs out, but it turns the score into a *ranking* ("better than 60% of programs") rather than a pass/fail check.
- **Some leakage only showed up through review.** The PSEO-match flag looked harmless but mostly recorded which source produced the label (PSEO labels pass 98% vs. 69% for Scorecard). Removing it barely changed accuracy, but the source gap itself remains a data limitation.

**Limitations**
- The model covers only the **first part of the earnings test** (earnings above $23,475), not the cost comparison, which has data for only 2,986 programs. The bar is lenient (78% pass).
- **74% of programs have no earnings label**, and the labeled set over-represents for-profit schools, so most scores are model predictions for programs unlike the training data.
- Most completion and placement values are **field-level medians**, not the program's own rates (only about 8% have their own ETPL data).
- The label is an **estimate**: all-completer earnings instead of Pell-recipient earnings, and an ETPL earnings index instead of BEA price parities.
- **Pell share** is a top predictor and may partly reflect who a school serves; we excluded race and ethnicity shares but kept Pell share, and flag it for the stakeholder.

---

## 🚀 **Next Steps**

- **Use the cost test where it exists:** add the full value-added comparison (earnings − $23,475 ≥ program cost) as a flag or a stricter target for the 2,986 programs with cost data.
- **Make the score must-pass where the law is must-pass:** cap the tier of programs that fail the earnings floor, and show a "standards met" count (0–4) next to the score.
- **Regional demand:** replace national BLS/O\*NET data with state OES wages, employment projections or job postings.
- **More program-level outcomes:** improve ETPL matching (fuzzy name matching, IPEDS IDs) to raise the 7–8% of programs with their own completion and placement rates.
- **Fairness:** extend the checks to HBCU, HSI, tribal and rural schools, test the score with and without Pell share, and consider calibrating by label source.
- **Validate with experts:** compare scores against programs states actually approve once Workforce Pell lists are published, and agree the weights and tier cutoffs with Sage Road Solutions.

---

## 📝 **License**

This project is licensed under the [MIT License](LICENSE).

---

## 📄 **References**

- U.S. Department of Education, [College Scorecard data](https://collegescorecard.ed.gov/data/)
- U.S. Census Bureau, [Post-Secondary Employment Outcomes (PSEO)](https://lehd.ces.census.gov/data/pseo_experimental.html)
- National Center for Education Statistics, [IPEDS](https://nces.ed.gov/ipeds/) and the [CIP–SOC crosswalk](https://nces.ed.gov/ipeds/cipcode/resources.aspx?y=56)
- U.S. Bureau of Labor Statistics, [Occupational Employment and Wage Statistics](https://www.bls.gov/oes/)
- National Center for O\*NET Development, [O\*NET database](https://www.onetcenter.org/database.html)
- U.S. Department of Labor, [Training Provider Results / ETPL](https://www.trainingproviderresults.gov/)
- Lundberg & Lee (2017), [A Unified Approach to Interpreting Model Predictions (SHAP)](https://arxiv.org/abs/1705.07874)
- Ke et al. (2017), [LightGBM: A Highly Efficient Gradient Boosting Decision Tree](https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree)

---

## 🙏 **Acknowledgements**

Thank you to our Challenge Advisor **Beth Davis** and **Sage Road Solutions** for the project and guidance, to our AI Studio coach and TA for their feedback (including the column review that shaped our feature set), and to Break Through Tech for the AI Studio program.
