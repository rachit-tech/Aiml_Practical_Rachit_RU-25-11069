import numpy as np
import pandas as pd
# FIX: removed sklearn; split, scaling, logistic regression and accuracy are done by hand

exam = pd.DataFrame({
    'Attendance':[95,90,85,80,78,75,72,70,65,60,55,50,45,40,88,68,82,58,92,48],
    'Internal':  [28,27,25,22,24,20,18,19,14,12,13,10,8,7,26,16,21,11,29,9],
    'Result':    [1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,0,1,0,1,0]})
X = exam[['Attendance','Internal']].values
y = exam['Result'].values

# FIX: replaces train_test_split (shuffle, then 70% train and 30% test)
idx = np.random.default_rng(1).permutation(len(y))
test, train = idx[:6], idx[6:]

# Scale using the training data only
mean, std = X[train].mean(axis=0), X[train].std(axis=0)

def prepare(a):
    scaled = (a - mean) / std
    return np.c_[np.ones(len(a)), scaled]      # extra column of 1s for the bias

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# FIX: replaces LogisticRegression (gradient descent)
w = np.zeros(3)
A = prepare(X[train])
for _ in range(1000):
    w -= 0.1 * A.T @ (sigmoid(A @ w) - y[train]) / len(train)

def predict(a):
    return (sigmoid(prepare(a) @ w) >= 0.5).astype(int)

# FIX: replaces accuracy_score
print("Test accuracy:", (predict(X[test]) == y[test]).mean())

new = np.array([[76, 17]])
print("New student:", "Pass" if predict(new)[0] == 1 else "Fail")