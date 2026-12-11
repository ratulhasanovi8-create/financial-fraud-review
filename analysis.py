"""Transaction review experiment. Run from the project directory."""
# %% Setup
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, average_precision_score, precision_recall_fscore_support

out = Path("outputs")
out.mkdir(exist_ok=True)
rng = np.random.default_rng(42)

# %% Create a reproducible 60-day transaction ledger
n = 60000
minute = np.sort(rng.integers(0, 60*24*60, n))
stamp = pd.Timestamp("2026-01-01") + pd.to_timedelta(minute, unit="m")
channel = rng.choice(["Mobile", "Web", "POS"], n, p=[.45,.35,.20])
amount = np.round(rng.lognormal(7, 1, n), 2)
new_device = rng.binomial(1,.15,n)
foreign = rng.binomial(1,.08,n)
night = (stamp.hour < 6).astype(int)
log_odds = -6.3 + 2*new_device + 2.3*foreign + night + .8*(np.log(amount)-7) + .6*(channel=="Web")
label = rng.binomial(1, 1/(1+np.exp(-log_odds)))
ledger = pd.DataFrame(dict(transaction_id=np.arange(1,n+1),timestamp=stamp,channel=channel,
    amount_bdt=amount,new_device=new_device,foreign_transaction=foreign,actual_fraud=label))
print("Rows, columns:", ledger.shape, "Missing cells:", ledger.isna().sum().sum(),
      "Duplicate IDs:", ledger.transaction_id.duplicated().sum(), "Fraud labels:", int(label.sum()))
print(ledger.head().to_string(index=False))

# %% Engineer pre-decision features and split by transaction time
x = pd.get_dummies(ledger[["channel","new_device","foreign_transaction"]], dtype=int)
x["log_amount"] = np.log1p(ledger.amount_bdt)
x["night"] = night
day = minute // 1440
train, valid, test = day < 36, (day >= 36) & (day < 48), day >= 48
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
model.fit(x[train], label[train])

# %% Set an illustrative 5 percent review capacity on validation scores
validation_scores = model.predict_proba(x[valid])[:,1]
threshold = float(np.quantile(validation_scores, .95))
score = model.predict_proba(x[test])[:,1]
pred = (score >= threshold).astype(int)
review = ledger[test].copy()
review["risk_score"] = score
review["flagged"] = pred
review["outcome"] = np.select([(pred==1)&(label[test]==1),pred==1,label[test]==1],
                              ["Detected fraud","False alert","Missed fraud"],default="Correct clear")
review.to_csv(out/"predictions.csv",index=False)

# %% Evaluate once on the final 12 days
tn,fp,fn,tp = map(int,confusion_matrix(label[test],pred,labels=[0,1]).ravel())
p,r,f,_ = precision_recall_fscore_support(label[test],pred,average="binary",zero_division=0)
metrics = dict(total=n, positives=int(label.sum()),train=int(train.sum()),validation=int(valid.sum()),
    test=int(test.sum()),threshold=threshold,tn=tn,fp=fp,fn=fn,tp=tp,precision=p,recall=r,f1=f,
    average_precision=average_precision_score(label[test],score))
(out/"metrics.json").write_text(json.dumps(metrics,indent=2))
assert len(review)==tn+fp+fn+tp and review.transaction_id.is_unique
print(json.dumps(metrics,indent=2))
print(pd.crosstab(review.channel,review.outcome))
