# Practical 29: Accuracy from a confusion matrix
# Formula: Accuracy = (TP + TN) / (TP + TN + FP + FN)

# FIX: removed sklearn; TP, TN, FP and FN are counted by hand
actual    = [1,0,1,1,0,1,0,0,1,0,1,0]
predicted = [1,0,1,0,0,1,1,0,1,0,1,0]

pairs = list(zip(actual, predicted))      # FIX: replaces confusion_matrix
tp = pairs.count((1, 1))
tn = pairs.count((0, 0))
fp = pairs.count((0, 1))
fn = pairs.count((1, 0))

print(f"TP={tp} TN={tn} FP={fp} FN={fn}")
print("Accuracy:", round((tp + tn) / (tp + tn + fp + fn), 4))