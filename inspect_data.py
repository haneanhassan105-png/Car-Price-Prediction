
import pandas as pd

# Read the dataset
data = pd.read_csv("dataset/UsedCarInfo.csv")

# Show dataset information
print("Dataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns)
print("\nFirst 5 Rows:")
print(data.head())
# هفحص الداتا للتأكد من وجود قيم مفقودة أو صفوف مكررة
print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Rows:")
print(data.duplicated().sum())

print("\nData Types:")
print(data.dtypes)

print("\nStatistical Summary:")
print(data.describe())
# هفحص بعض العينات من الأعمدة المهمة مثل السعر، سعة الطاقة، وعدد الكيلومترات المقطوعة
print("\nSample Prices:")
print(data["price"].head(10))

print("\nSample Energy Capacity:")
print(data["energy_capacity"].head(10))

print("\nSample Kilometers:")
print(data["kilometers_run"].head(10))
# بعد ما شفت العينات، هبدأ أنظف الأعمدة المهمة من أي رموز أو نصوص غير ضرورية
# Clean price
data["price"] = data["price"].str.replace("Tk ", "", regex=False)
data["price"] = data["price"].str.replace(",", "", regex=False)

# Clean energy capacity
data["energy_capacity"] = data["energy_capacity"].str.replace(" cc", "", regex=False)
data["energy_capacity"] = data["energy_capacity"].str.replace(",", "", regex=False)

# Clean kilometers
data["kilometers_run"] = data["kilometers_run"].str.replace(" km", "", regex=False)
data["kilometers_run"] = data["kilometers_run"].str.replace(",", "", regex=False)

# Convert columns to numeric
columns = ["price", "energy_capacity", "kilometers_run"]

for column in columns:
    data[column] = pd.to_numeric(data[column], errors="coerce")

# Check the result
print("\nCleaned Data:")
print(data[columns].head(10))

print("\nNew Data Types:")
print(data[columns].dtypes)

print("\nMissing Values After Cleaning:")
print(data[columns].isnull().sum())
# خلال عملية التنظيف، قد تظهر بعض القيم المفقودة في الأعمدة المهمة. هنعرض الصفوف اللي فيها قيم مفقودة في عمود سعة الطاقة
print("\nRows with Missing Energy Capacity:")

print(
    data[data["energy_capacity"].isnull()]
)
print(data.loc[5838].to_string())
# Fix missing energy capacity
data.loc[5838, "energy_capacity"] = 1000

# Check the result
print(data.loc[5838].to_string())

print("\nMissing Values:")
print(data.isnull().sum())
print("\nTop 10 Car Brands:")
print(data["brand"].value_counts().head(10))

print("\nPrice Statistics:")

print("Mean Price:", data["price"].mean())
print("Median Price:", data["price"].median())
print("Minimum Price:", data["price"].min())
print("Maximum Price:", data["price"].max())

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 5))

sns.histplot(data["price"], bins=50, kde=True)

plt.title("Distribution of Car Prices")
plt.xlabel("Price")
plt.ylabel("Number of Cars")

plt.show()