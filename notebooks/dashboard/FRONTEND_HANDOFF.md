# Workforce Pell Dashboard — Frontend Handoff

## 1. Data integration

- Use dashboard_data_phase2.json for Phase 2 integration.
- Preserve dashboard_data_real.json as the verified Phase 1 baseline.
- Update the JSON loading path in dasboard.ipynb.
- Do not overwrite the recovered JSON using the legacy
  data-generation cell.
- Preserve dashboard_data.json as the original reference.
- Edit the notebook rather than the generated HTML.

## 2. Dashboard data structure

| Section | Contents |
|---|---|
| summary | 29 fields |
| institutions | 3,075 records |
| states | 58 geographic records |
| programs | 26,678 records |
| model | 19 fields |
| fairness | 3 ownership groups |
| metadata | Methodology, provenance and validation |

All six original dashboard sections and their required
fields have been preserved.

## 3. Opportunity scores

The composite opportunity score is not a probability.

Institution scores are calculated as the mean of usable
program composite scores.

Program scores require at least three scoring components.

Tier thresholds:
- High: 75 or above
- Medium: 50 to below 75
- Low: below 50
- Not enough data: insufficient scoring components

Expected institution tier counts:
- High: 73
- Medium: 1,009
- Low: 1,882
- Not enough data: 111

The frontend already supports dynamic tier thresholds
and the fourth tier. Preserve this functionality.

## 4. Missing values

Expected missing values:
- Institution composite scores: 111
- Program composite scores: 2,325
- Institution completion rates: 846
- Institution median earnings: 996

Requirements:
- Display missing values as N/A.
- Never convert null scores into zero.
- Exclude missing scores from top-score rankings.
- Keep unscored institutions searchable and filterable.
- Do not display provisional_score as a valid composite
  opportunity score.

## 5. Earnings readiness

Program probability represents the calibrated probability
of positive locally adjusted value-added earnings.

Readiness thresholds:
- Ready: probability >= 0.70
- Borderline: probability >= 0.30 and < 0.70
- Not ready: probability < 0.30

Institution p_ready, p_borderline and p_not_ready are
shares of programs in each readiness category.

Required changes:
- Rename Probability ready to Share of programs ready.
- Clarify that readiness is an earnings-based proxy,
  not official Workforce Pell eligibility.
- Keep earnings readiness separate from composite tiers.

## 6. SHAP interpretation

Global importance:
- Values represent mean absolute SHAP contributions.
- Units are raw model log-odds.
- Replace the frequency-based chart heading with
  Global earnings prediction drivers.

Institution drivers:
- Values represent mean signed SHAP contributions.
- Preserve positive and negative directions.
- Rename Why this score (SHAP) to
  Earnings prediction drivers (SHAP).

SHAP explains the final fitted LightGBM model, not the
composite score or calibrated probability.

SHAP does not establish causality.

Potential leakage and provisional feature definitions
remain under review.

## 7. Model evaluation

The primary evaluation cards represent raw LightGBM
held-out performance.

Expected metrics:
- Accuracy: 0.933096
- ROC-AUC: 0.970723
- F1: 0.956881

Expected confusion matrix:
- TN: 268
- FP: 36
- FN: 58
- TP: 1,043

Recovered calibration metrics are available separately
under model.calibration.

Do not combine raw and calibrated metrics without labels.

## 8. Ownership fairness

Score gaps represent differences between group mean
institution composite scores and the overall mean.

Expected score gaps:
- Private for-profit: -8.1454 points
- Private non-profit: +8.7794 points
- Public: +10.7136 points

These are descriptive differences, not evidence of
discrimination or fairness certification.

## 9. Program and geographic identifiers

- Preserve CIP codes as four-character strings.
- Preserve all leading zeros.
- Preserve integer UNITID identifiers.
- Do not invent missing geographic records.
- South Dakota is absent from the current dataset.
- Geographic records include states, DC, territories
  and freely associated states.

## 10. Phase 2 external data

Phase 2 now includes occupation mappings, national median annual
occupational wages, available clock hours, geographic earnings
context, expanded fairness records, and provisional criteria.

Annual openings, state-specific wages, state demand indices,
and ACS socioeconomic indicators remain outside the current scope.
See Sections 15–23 for Phase 2 integration details.

Continue displaying unavailable values as N/A.
Do not substitute fabricated values.

## 11. Browser performance and safety

Existing JSON size: approximately 8.43 MiB.
New JSON size: approximately 31.72 MiB.
Increase: approximately 3.76 times.

Requirements:
- Test initial dashboard loading time.
- Test institution and program search responsiveness.
- Preserve institution pagination.
- Consider program pagination instead of only displaying
  the first 200 matching records.
- Avoid rendering all 26,678 program rows simultaneously.
- Verify safe JSON embedding inside the HTML script.
- Escape data-derived strings inserted into innerHTML.
- Test standalone HTML and notebook iframe rendering.

If performance becomes unacceptable, coordinate with
Person A before removing fields or splitting the payload.

## 12. Frontend acceptance checklist

- [ ] Load the recovered dashboard JSON.
- [ ] Confirm all seven original sections remain readable.
- [ ] Confirm all nine Phase 2 sections are readable.
- [ ] Verify overview population and score KPIs.
- [ ] Verify all four institution tiers.
- [ ] Verify null score handling and rankings.
- [ ] Verify institution search, filters and pagination.
- [ ] Verify institution completion and earnings cards.
- [ ] Verify earnings readiness labels and donuts.
- [ ] Verify signed institution SHAP charts.
- [ ] Verify global SHAP importance labels and units.
- [ ] Verify geographic map and state details.
- [ ] Verify program search and CIP formatting.
- [ ] Verify held-out evaluation metrics.
- [ ] Verify ownership score gaps.
- [ ] Verify unavailable Phase 2 fields.
- [ ] Check browser console for JavaScript errors.
- [ ] Test browser performance.
- [ ] Confirm scoring presentation with the team.

## 13. Current status

- Backend payload assembly: complete.
- Backend assembly validation: 39/39 passed.
- Independent payload validation: 54/54 passed.
- Frontend source inspection: 12/12 passed.
- Final JSON export: complete.
- Frontend runtime compatibility: not yet verified.
- Phase 2 backend integration and JSON export: complete.
- Phase 2 frontend integration and runtime acceptance: pending.
- Potential feature leakage review: unresolved.

## 14. Final export verification

- Export date: December 11, 2026.
- Output: dashboard_data_real.json.
- File size: 33,257,650 bytes (31.72 MiB).
- Active notebook cells executed: 65/65.
- Registered construction checks: 244/244.
- Pre-export validation: 49/49.
- Export candidate checks: 19/19.
- Saved-file checks: 7/7.
- Export runtime checks: 23/23.
- Independent saved-file verification: 55/55.
- Original schema verification: 6/6.
- Recovered artifact hashes: 4/4.
- Protected source hashes: 11/11.
- Failed checks: 0.

SHA-256:

`f085c04583ea5a72405e9f97f0f1bdcc945338566d4010c1d9ad88fd8f338159`

Independent verification was performed directly on the
saved JSON without modifying it or rerunning the notebook.

The embedded independent verification status remains
unchanged to preserve the exported file's SHA-256 hash.
This document records the subsequent successful audit.

Phase 1 Person A backend implementation is complete.

Frontend runtime acceptance, team scoring presentation
approval, and potential feature leakage review remain
pending.


## 15. Phase 2 data integration

- Primary output: dashboard_data_phase2.json.
- Schema version: 2.0.
- Dashboard phase: 2.
- File size: 39,450,064 bytes (37.62 MiB).
- Export timestamp: 2026-12-11T20:34:13.795746+00:00.
- Phase 1 JSON remains unchanged.
- No model retraining or original score changes.

The Phase 2 payload contains nine top-level sections:

- `summary`: 29 entries.
- `institutions`: 3,075 entries.
- `states`: 58 entries.
- `programs`: 26,678 entries.
- `model`: 19 entries.
- `fairness`: 10 entries.
- `metadata`: 28 entries.
- `validation`: 3 entries.
- `sources`: 6 entries.


Existing Phase 1 record fields remain available.
Frontend runtime compatibility must still be tested.

## 16. Phase 2 field definitions

### Programs

| Field | Definition |
| --- | --- |
| `soc_code` | Selected primary SOC occupation code |
| `soc_title` | Selected primary occupation title |
| `occupation_weight` | Relative employment weight, not placement probability |
| `n_candidate_occupations` | Number of candidate occupations for the CIP code |
| `occupation_mapping_method` | Exact crosswalk match or heuristic SOC substitution |
| `median_wage` | National median annual occupational wage in USD |
| `clock_hours` | Available ETPL contact hours; definition not independently verified |

### States

| Field | Definition |
| --- | --- |
| `local_earnings_index` | Effective geographic earnings adjustment index |
| `local_index_level` | Geographic level used for the effective index |
| `local_earnings_index_state` | State-specific earnings index when available |
| `local_earnings_index_region` | Regional earnings index |

### Fairness

| Field | Definition |
| --- | --- |
| `dimension` | Ownership or institution indicator |
| `n_institutions` | Total institutions in the group |
| `n_scored_institutions` | Institutions with usable composite scores |
| `n_unscored_institutions` | Institutions without usable composite scores |
| `score_coverage` | Fraction of institutions with usable scores |
| `mean_score` | Mean composite score among scored institutions |
| `mean_score_gap` | Group mean minus overall institution mean |
| `review_flag` | Provisional descriptive review classification |



## 17. Occupation mapping and wages

- Programs: 26,678.
- Mapped programs: 26,234 (98.34%).
- Exact crosswalk mappings: 25,760.
- Heuristic SOC substitutions: 474.
- Unmapped programs: 444.
- Unique mapped occupations: 138.
- Available national median annual wages: 26,234.
- Missing wages: 444.

Display SOC codes and occupation titles alongside program information.
Allow program searches to match occupation titles and SOC codes.

Occupation weights are relative employment-based mapping weights,
not graduate placement probabilities or validated confidence scores.

Median wages come from the repository's 2025 BLS OEWS data.
They represent national occupational wages in USD per year,
not starting salaries, graduate earnings, or state-specific wages.

Display unavailable mappings and wages as N/A.
Do not introduce annual openings or substitute missing wages.

## 18. Geographic earnings context

- Geographic locations: 58.
- State-specific earnings indices: 38.
- Regional fallback indices: 20.
- Effective index coverage: 100%.

The local earnings index describes relative program earnings
compared with national field-level earnings.

Display the effective index together with its source level.
Distinguish state-specific values from regional fallback values.

Do not label this index as labor demand, cost of living,
or an official state occupational wage measure.

The source year remains unverified.
ACS indicators and state demand indices are not included.

## 19. Fairness flags and gaps

- Ten subgroup records.
- Three ownership groups.
- Seven institution-indicator groups.
- 3,075 institutions, including 2,964 scored institutions.
- Overall reference score: 43.48631952405246.

Review flag distribution:

- Review recommended: 1.
- Limited sample: 4.
- Below review threshold: 5.

Display group size, scored population, coverage, mean score,
signed score gap, and review flag.

The original score_gap field remains available as an alias
for mean_score_gap.

Review thresholds are provisional.
Institution indicators can overlap and do not describe
individual student demographics.

Score differences are descriptive, not causal evidence
or proof of discrimination or fairness.

## 20. Provisional Workforce Pell criteria

| Criterion | Pass | Fail | Unknown | Coverage |
| --- | ---: | ---: | ---: | ---: |
| Clock-hour range | 994 | 1,663 | 24,021 | 9.96% |
| ETPL length flag | 271 | 3,198 | 23,209 | 13.00% |
| Program completion proxy | 1,128 | 975 | 24,575 | 7.88% |
| Q2 employment proxy | 1,217 | 671 | 24,790 | 7.08% |
| Positive earnings proxy | 5,503 | 1,521 | 19,654 | 26.33% |
| Value-added earnings proxy | 506 | 2,480 | 23,692 | 11.19% |
| Sub-baccalaureate institution | 18,222 | 8,456 | 0 | 100.00% |
| O*NET demand proxy | 24,280 | 1,613 | 785 | 97.06% |


All eight criteria are provisional analytical checks,
not official Workforce Pell eligibility determinations.

Display Pass, Fail, and Unknown separately.
Do not treat unknown observations as failures.

Clock-hour availability:
- Available: 2,657 programs.
- Missing: 24,021 programs.
- No clock-hour imputation.

Raw clock-hour ranges and ETPL length flags are distinct checks.
Their documented discrepancies remain unresolved:

- 40 length-flag passes outside the clock-hour range.
- 763 length-flag failures inside the range.
- 812 length-flag failures with missing clock hours.

Expert review and supporting documentation arrays remain empty
until genuine review evidence and references are available.

## 21. Source provenance and limitations

The sources array contains six source records.
Each record documents its source identifier, name, path,
year, SHA-256 hash, usage, and year basis.

- **CIP-to-SOC Crosswalk** — Unverified. CIP 2020 / SOC 2018 classifications.
- **CIP-to-SOC Employment Bridge** — Unverified. Primary occupation selection and relative weights.
- **BLS Occupational Employment and Wage Statistics** — 2025. National median annual occupational wages.
- **Merged ETPL Dataset** — Unverified. Geographic earnings indices.
- **Processed Model Features** — Unverified. Institution indicators and provisional criteria.
- **Phase 1 Dashboard Payload** — Unverified. Original scores, predictions and dashboard records.

### Documented limitations

- Primary occupation mappings do not establish graduate placement.
- Heuristic SOC substitutions are not independently verified equivalencies.
- National occupational wages are not graduate or starting salaries.
- Annual openings and state-specific wages are unavailable in the selected sources.
- Geographic earnings indices are not labor demand indices.
- Geographic earnings source year remains unverified.
- ACS socioeconomic indicators are not included.
- Institution subgroup score gaps are descriptive, not causal.
- Fairness review thresholds are provisional and do not certify fairness.
- Institution indicators do not establish individual student demographics.
- Clock-hour coverage is limited and the source definition remains unverified.
- ETPL length flags and contact-hour ranges contain unresolved discrepancies.
- Criteria are provisional proxies, not official Workforce Pell eligibility determinations.
- Expert review and supporting documentation remain pending.
- Frontend compatibility and browser performance remain unverified.


## 22. Phase 2 frontend acceptance checklist

- [ ] Load dashboard_data_phase2.json.
- [ ] Confirm schema version 2.0 and all nine sections.
- [ ] Preserve existing Phase 1 scores and visualizations.
- [ ] Display occupation titles and SOC codes.
- [ ] Enable occupation-based program search.
- [ ] Display national median annual wages with correct units.
- [ ] Display available clock hours without imputation.
- [ ] Display missing values as N/A or Unknown as appropriate.
- [ ] Display geographic earnings indices and fallback levels.
- [ ] Display all ten fairness groups and review flags.
- [ ] Display all eight provisional criteria and coverage.
- [ ] Handle empty expert review and documentation arrays.
- [ ] Display source provenance and limitations.
- [ ] Confirm unsupported fields are not fabricated.
- [ ] Verify safe JSON embedding and HTML escaping.
- [ ] Test search, filtering, sorting, and pagination.
- [ ] Test standalone HTML and notebook iframe rendering.
- [ ] Check browser console and loading performance.
- [ ] Obtain team approval of scoring presentation.
- [ ] Obtain expert review before making eligibility claims.

## 23. Phase 2 final export verification

- Active notebook cells executed: 25/25.
- Registered notebook checks: 554/554.
- Pre-export validation: 57/57 (included above).
- Export candidate validation: 12/12 (included above).
- Saved-file validation: 12/12 (included above).
- Independent saved-file verification: 53/53.
- Combined checks: 607/607.
- Source hashes verified: 6/6.
- Audit errors: 0.
- Phase 1 preserved: True.
- Phase 2 unchanged during independent audit: True.

SHA-256:

`32e926dcd0c34a4bdab203593adea12912a8cf6691eed6323182a97c0fa4f1b8`


The independent audit was performed in a fresh Python process
without modifying either exported JSON file.

The embedded independent verification flag remains unchanged
to preserve the published SHA-256 hash. This document records
the subsequent successful audit.

The export currently prevents overwriting an existing Phase 2
JSON. Full notebook rerun compatibility remains pending.

Frontend runtime acceptance, expert review, official eligibility
verification, team scoring approval, and potential feature
leakage review remain outstanding.
