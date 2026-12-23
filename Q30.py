# Practical 30: Loan approval with rule-based and distance-based classifiers
# Metrics: Precision = TP/(TP+FP), Recall = TP/(TP+FN), F1 = 2PR/(P+R)

import numpy as np
import pandas as pd
# FIX: removed sklearn; split, scaling, KNN and metrics are written by hand

loan = pd.DataFrame({
    'Income':  [60,25,80,30,45,90,20,55,35,70,28,65,40,85,22,50,75,33,48,26],
    'Credit':  [750,580,800,600,710,780,550,690,720,640,590,730,610,760,620,700,770,560,660,680],
    'Approved':[1,0,1,0,1,1,0,1,1,1,0,1,0,1,0,1,1,0,0,0]})

# FIX: replaces train_test_split (stratified: 40% of each class goes to test)
rng = np.random.default_rng(7)
test_idx = []
for c in [0, 1]:
    rows = rng.permutation(loan.index[loan['Approved'] == c])
    test_idx += list(rows[:int(round(0.4 * len(rows)))])
test, train = loan.loc[test_idx], loan.drop(test_idx)

X_tr, y_tr = train[['Income','Credit']].values, train['Approved'].values
X_te, y_te = test[['Income','Credit']].values, test['Approved'].values

# FIX: replaces precision_score, recall_score, f1_score
def evaluate(name, actual, pred):
    tp = np.sum((actual == 1) & (pred == 1))
    fp = np.sum((actual == 0) & (pred == 1))
    fn = np.sum((actual == 1) & (pred == 0))
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    print(f"{name}: Precision={precision:.3f}  Recall={recall:.3f}  F1={f1:.3f}")

# Rule-based: income in thousands
rule_pred = ((X_te[:, 0] >= 40) & (X_te[:, 1] >= 650)).astype(int)
evaluate("Rule-based", y_te, rule_pred)

# FIX: replaces StandardScaler (scale first, or Credit would dominate the distance)
mean, std = X_tr.mean(axis=0), X_tr.std(axis=0)
A, B = (X_tr - mean) / std, (X_te - mean) / std

# FIX: replaces KNeighborsClassifier
def knn_predict(point, k=3):
    dist = np.sqrt(((A - point) ** 2).sum(axis=1))    # Euclidean distance
    nearest = np.argsort(dist)[:k]
    return int(y_tr[nearest].sum() > k / 2)           # majority vote

knn_pred = np.array([knn_predict(p) for p in B])
evaluate("KNN (k=3)", y_te, knn_pred)