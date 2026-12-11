# Workforce Pell Dashboard — Frontend Handoff

## 1. Data integration

- Use dashboard_data_real.json after final backend export.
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

The following fields are not integrated yet:
- Occupation titles and SOC codes
- Clock hours
- Annual job openings
- Median occupational wages
- State demand index
- ACS socioeconomic indicators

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
- [ ] Confirm all seven top-level sections are readable.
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
- Phase 2 integration: pending.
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
