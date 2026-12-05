#1. FPL19: NumPy Array Analyzer
import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

print("Elements at odd indices:", arr[1::2])

#2. FPL20: Pandas Filtering and Sorting
import pandas as pd

n = int(input())
data = []

for i in range(n):
    name, marks, attendance = input().split()

    data.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(data)

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible Students:", len(eligible))  

#3. FPL21: Missing-Value Cleaning and Group Summary
import pandas as pd

n = int(input())

data = []

for i in range(n):
    category, value = input().split()
    data.append([category, value])

df = pd.DataFrame(data, columns=["Category", "Value"])

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = df["Value"].isna().sum()

df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean()))

print("Missing Values Filled:", missing_count)

result = df.groupby("Category")["Value"].mean().sort_index()

print("Category Averages:")
for category, average in result.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved to cleaned_data.csv")