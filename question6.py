import pandas as pd

# load the file
crime_df = pd.read_csv("crime.csv")

# create the risk column
risk_list = []

for value in crime_df["ViolentCrimesPerPop"]:
    if value >= 0.50:
        risk_list.append("HighCrime")
    else:
        risk_list.append("LowCrime")

crime_df["risk"] = risk_list

# group and average unemployment
grouped = crime_df.groupby("risk")["PctUnemployed"].mean()

# print results clearly
if "HighCrime" in grouped:
    print("Average unemployment (HighCrime):", grouped["HighCrime"])
else:
    print("Average unemployment (HighCrime): not found")

if "LowCrime" in grouped:
    print("Average unemployment (LowCrime):", grouped["LowCrime"])
else:
    print("Average unemployment (LowCrime): not found")