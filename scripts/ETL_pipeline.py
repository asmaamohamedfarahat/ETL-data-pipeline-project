import pandas as pd
# Extract
data = {
    "customer_id": [1,2,3,4,5],
    "name": ["Ali","Sara","Omar","Mona","Ali"],
    "age": [25,30,None,28,25],
    "city": ["Cairo","Giza","Cairo","Alex","Cairo"]
}
df = pd.DataFrame(data)
print("Original Data")
print(df)
# Transform
df = df.dropna()
df = df.drop_duplicates()
df["name"] = df["name"].str.lower()
print("Cleaned Data")
print(df)
# Load
df.to_csv("clean_data.csv", index=False)
print("ETL Pipeline Completed")
