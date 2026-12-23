import pandas as pd  # FIX: was "mport"
# FIX: removed both sklearn imports; Naive Bayes is now calculated by hand

df = pd.DataFrame({
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast','Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
    'Windy':   ['No','Yes','No','No','No','Yes','Yes','No','No','No','Yes','Yes','No','Yes'],
    'Play':    ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']})

test = {'Outlook': 'Sunny', 'Windy': 'Yes'}
scores = {}

for c in ['No', 'Yes']:
    subset = df[df['Play'] == c]
    score = len(subset) / len(df)                    # prior P(class)

    for feature, value in test.items():
        count = (subset[feature] == value).sum()
        k = df[feature].nunique()                    # number of categories
        score *= (count + 1) / (len(subset) + k)     # Laplace smoothing

    scores[c] = score

total = sum(scores.values())
probs = {c: round(float(s / total), 3) for c, s in scores.items()}

print("Prediction:", max(scores, key=scores.get))
print("Probabilities:", probs)