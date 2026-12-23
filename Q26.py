import pandas as pd
# FIX: removed the sklearn import; both methods are now calculated with pandas

data = pd.DataFrame({'Age':[18,22,25,30,45], 'Salary':[15000,25000,32000,50000,90000]})

minmax = (data - data.min()) / (data.max() - data.min())   # FIX: replaces MinMaxScaler
std = (data - data.mean()) / data.std(ddof=0)              # FIX: replaces StandardScaler

print("Original\n", data)
print("\nMin-Max\n", minmax.round(3))
print("\nStandardized\n", std.round(3))