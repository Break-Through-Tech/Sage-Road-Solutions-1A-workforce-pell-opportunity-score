"""Regenerate the figures and held-out test metrics used in README.md.

Run from the repository root:  python reports/make_readme_figures.py
Reads the saved model features, predictions and Opportunity Scores; writes PNGs to reports/figures/.
"""
import base64
import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score, roc_curve

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "reports" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
FPL_150 = 23_475
TARGET = "vae_positive_local"

dictionary = pd.read_csv(ROOT / "data" / "processed" / "model" / "feature_dictionary.csv")
CATEGORICAL = dictionary.loc[dictionary["type"] == "categorical", "feature"].tolist()
df = pd.read_csv(ROOT / "data" / "processed" / "model" / "model_features.csv", low_memory=False,
                 dtype={c: str for c in CATEGORICAL})
labeled = df[df[TARGET].notna()]


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG_DIR / name, dpi=110)
    plt.close(fig)
    print("saved", FIG_DIR / name)


# 1. EDA: which programs have a label, and how often they pass, by school type
by_type = pd.DataFrame({
    "Share of programs with earnings data": df.groupby("control")[TARGET].apply(lambda s: s.notna().mean()),
    "Pass rate (labeled programs)": labeled.groupby("control")[TARGET].mean(),
})
fig, ax = plt.subplots(figsize=(7, 4))
by_type.plot.bar(ax=ax, rot=0)
for container in ax.containers:
    ax.bar_label(container, fmt="{:.0%}", fontsize=8)
ax.set_ylim(0, 1.1)
ax.set_ylabel("Share")
ax.set_xlabel("")
ax.set_title("Label coverage and earnings pass rate by school type")
save(fig, "eda_labels_by_school_type.png")

# 2. EDA: median locally adjusted year-1 earnings for the 12 most common labeled fields
fields = (labeled.groupby("cipdesc")["earnings_1yr_local_adj"]
                 .agg(["size", "median"]).nlargest(12, "size").sort_values("median"))
fields.index = fields.index.str.rstrip(".").str[:45]
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(fields.index, fields["median"])
ax.axvline(FPL_150, color="black", linestyle="--", linewidth=1, label="150% of poverty line ($23,475)")
ax.set_xlabel("Median locally adjusted year-1 earnings ($)")
ax.set_title("Graduate earnings, 12 most common fields")
ax.legend(loc="lower right")
save(fig, "eda_earnings_by_field.png")

# 3. Results: ROC curves and metrics on the held-out test set
MODELS = {
    "LR baseline": ("lr_tfidf/lr_tfidf_predictions.csv", "p_vae_lr", 0.5),
    "LR tuned": ("lr_tfidf_tuned/lr_tfidf_tuned_predictions.csv", "p_vae_lr_tuned",
                 joblib.load(ROOT / "models" / "lr_tfidf_tuned" / "lr_tfidf_tuned_model.joblib")["threshold"]),
    "CatBoost": ("catboost/catboost_predictions.csv", "p_vae_catboost", 0.5),
    "LightGBM": ("lgbm_xgboost/lgbm_predictions.csv", "p_vae_gbm", 0.5),
}
rows = []
fig, ax = plt.subplots(figsize=(6, 5))
for name, (path, col, thr) in MODELS.items():
    p = pd.read_csv(ROOT / "models" / path)
    t = p[p["split"] == "test"]
    y, prob = t[TARGET].astype(int), t[col]
    pred = (prob >= thr).astype(int)
    rows.append({"model": name, "accuracy": accuracy_score(y, pred), "precision": precision_score(y, pred),
                 "recall": recall_score(y, pred), "f1": f1_score(y, pred), "roc_auc": roc_auc_score(y, prob)})
    fpr, tpr, _ = roc_curve(y, prob)
    ax.plot(fpr, tpr, label=f"{name} (AUC {roc_auc_score(y, prob):.3f})")
ax.plot([0, 1], [0, 1], linestyle=":", color="grey", label="Always 'meets' (AUC 0.500)")
ax.set_xlabel("False positive rate")
ax.set_ylabel("True positive rate")
ax.set_title("ROC curves, held-out test set (1,405 programs)")
ax.legend(fontsize=8)
save(fig, "results_roc_test.png")
print(pd.DataFrame(rows).set_index("model").round(3).to_string())

# 4. Results: SHAP summary plot of the final LightGBM model, copied from the output of gbm.ipynb
# (the saved model was pickled with a different scikit-learn version, so the plot is taken from the notebook)
gbm_nb = json.loads((ROOT / "notebooks" / "modeling" / "lgbm_xgboost" / "gbm.ipynb").read_text(encoding="utf-8"))
shap_cell = next(c for c in gbm_nb["cells"] if c["cell_type"] == "code" and "shap.summary_plot" in "".join(c["source"]))
png = next(o["data"]["image/png"] for o in shap_cell["outputs"] if "image/png" in o.get("data", {}))
(FIG_DIR / "results_shap_summary.png").write_bytes(base64.b64decode(png))
print("saved", FIG_DIR / "results_shap_summary.png")

# 5. Results: Opportunity Score tiers by school type
scores = pd.read_csv(ROOT / "models" / "opportunity_score" / "opportunity_scores.csv")
tiers = ["Low", "Medium", "High", "Not enough data"]
share = pd.crosstab(scores["control"], scores["opportunity_tier"], normalize="index").reindex(columns=tiers).fillna(0)
fig, ax = plt.subplots(figsize=(8, 4))
share.plot.barh(stacked=True, ax=ax)
ax.set_xlabel("Share of programs")
ax.set_ylabel("")
ax.set_title("Opportunity Score tier by school type (26,678 programs)")
ax.legend(title="Tier", fontsize=8, loc="upper left", bbox_to_anchor=(1.01, 1))
save(fig, "results_tiers_by_school_type.png")
