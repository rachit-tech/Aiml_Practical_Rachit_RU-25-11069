# Practical 28: Bias-Variance tradeoff
# Idea: A tight constraint (shallow tree) causes high bias (underfitting). A loose one (deep tree) causes high variance (overfitting).

import numpy as np
import matplotlib.pyplot as plt
# FIX: removed sklearn; data, split and decision tree are written by hand

# FIX: replaces make_moons (two noisy half circles)
rng = np.random.default_rng(42)
t = np.linspace(0, np.pi, 150)
top = np.c_[np.cos(t), np.sin(t)]
bottom = np.c_[1 - np.cos(t), 0.5 - np.sin(t)]
X = np.vstack([top, bottom]) + rng.normal(0, 0.3, (300, 2))
y = np.array([0]*150 + [1]*150)

# FIX: replaces train_test_split (70% train, 30% test)
idx = rng.permutation(300)
X_tr, y_tr = X[idx[:210]], y[idx[:210]]
X_te, y_te = X[idx[210:]], y[idx[210:]]

def gini(labels):                                # impurity of a node
    p = labels.mean()
    return 2 * p * (1 - p)

# FIX: replaces DecisionTreeClassifier
def build(X, y, depth):
    majority = int(y.mean() >= 0.5)
    if depth == 0 or gini(y) == 0:
        return majority                          # leaf node
    best, best_score = None, float('inf')
    for f in range(X.shape[1]):
        values = np.unique(X[:, f])
        for thr in (values[:-1] + values[1:]) / 2:
            left = X[:, f] <= thr
            score = left.sum()*gini(y[left]) + (~left).sum()*gini(y[~left])
            if score < best_score:
                best, best_score = (f, thr, left), score
    if best is None:
        return majority
    f, thr, left = best
    return (f, thr, build(X[left], y[left], depth-1), build(X[~left], y[~left], depth-1))

def predict_one(node, row):
    while isinstance(node, tuple):
        f, thr, l, r = node
        node = l if row[f] <= thr else r
    return node

def accuracy(tree, X, y):
    return np.mean([predict_one(tree, row) for row in X] == y)

depths = range(1, 13)
train_acc, test_acc = [], []
for d in depths:
    tree = build(X_tr, y_tr, d)
    train_acc.append(accuracy(tree, X_tr, y_tr))
    test_acc.append(accuracy(tree, X_te, y_te))
    print(f"depth={d:2d}  train={train_acc[-1]:.3f}  test={test_acc[-1]:.3f}")

plt.plot(depths, train_acc, marker='o', label='Train')
plt.plot(depths, test_acc, marker='s', label='Test')
plt.xlabel('max_depth'); plt.ylabel('Accuracy'); plt.title('Bias-Variance Tradeoff'); plt.legend(); plt.show()

# Observation: At small depth train accuracy is low (underfitting). As depth grows, train accuracy reaches 1.0 while test accuracy stops improving or drops (overfitting). Choose the depth with the best test accuracy.