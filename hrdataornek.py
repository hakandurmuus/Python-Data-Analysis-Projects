import pandas as pd
import numpy as np

#SORU 0
df = pd.read_csv("HR_Data.csv")

#SORU 1
df.drop(columns="Unnamed: 0",axis=1,inplace=True)

#SORU 2
df["Hire_Date"] = pd.to_datetime(df["Hire_Date"], errors='coerce')

#SORU 3
df_it = df[df["Department"] == "IT"]
result = df[(df["Department"] == "Marketing") & (df["Work_Mode"] == "Remote")]

#SORU 5
result = df.sort_values(by="Experience_Years", ascending=False, ignore_index=True)

#SORU 6
result = df.groupby("Department", as_index=False)["Salary_INR"].mean()

#SORU 7
result = df["Department"].value_counts()

# SORU - 9
result = df.groupby("Status")["Experience_Years"].mean()

# SORU - 10
df["Country"] = df["Location"].str.split(",").str[1].str.strip()

# SORU - 11
df["Last_Name"] = df["Full_Name"].str.split(" ").str[-1]

# SORU - 12
result = df[df["Job_Title"].str.contains("manager",case=False,na=False)]

# SORU - 13
df["Year"] = (df["Hire_Date"]).dt.year

# SORU - 14
df_indexed = df.set_index("Hire_Date")
trend = df_indexed.resample("YE").size()

# SORU - 15
df["Month"] = (df["Hire_Date"]).dt.month

# Soru - 16
result = df[df["Status"].isin(["Active", "Resigned"])].groupby("Status")["Performance_Rating"].mean()


# SORU - 17 Yöntem 1: Fonksiyon bazlı çözüm (İlk yaklaşımım)
def salary_category(salary):
    if salary < 500000:
        return "Düşük"
    elif salary >= 500000 and salary < 1000000:
        return "Orta"
    else:
        return "Yüksek"

df["Salary_Category"] = df["Salary_INR"].apply(salary_category)

# -SORU 17 # Yöntem 2: AI destekli optimizasyon (Best Practice)
# Büyük verilerde performans artışı için 'pd.cut' kullanımı önerildi.
bins = [0, 500000, 1000000, float('inf')]
labels = ["Düşük", "Orta", "Yüksek"]

df["Salary_Category"] = pd.cut(df["Salary_INR"], bins=bins, labels=labels)

# -SORU 17 Yöntem 3: Numpy Select (np.select) - VEKTÖRİZE İŞLEM
# Çoklu koşullar için apply'dan çok daha hızlıdır.
# Koşullar listesi
conditions = [
    (df["Salary_INR"] < 500000),
    (df["Salary_INR"] >= 500000) & (df["Salary_INR"] < 1000000)
]

# Sonuçlar listesi
choices = ["Düşük", "Orta"]

# Uygulama (default='Yüksek' -> hiçbiri değilse Yüksek yaz)
df["Salary_Category"] = np.select(conditions, choices, default="Yüksek")



# SORU - 18
result = df.pivot_table(values="Performance_Rating",index="Department",columns="Work_Mode",aggfunc="mean")


print(result)