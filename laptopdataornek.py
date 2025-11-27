import pandas as pd


#SORU 0
df = pd.read_csv("laptop_price.csv",encoding="latin-1")

#SORU 1
df["Ram"] = df["Ram"].str.extract(r"(\d+)").astype(int)

#SORU 2
df["Weight"] = df["Weight"].str.extract(r"([\d\.]+)").astype(float)

#SORU 3
df["Price_TL"] = df["Price_euros"] * 50

#SORU 4
result = df.groupby("Company")["Price_TL"].mean().sort_values(ascending=False)

#SORU 5
result = df["TypeName"].value_counts().loc[["Gaming", "Ultrabook"]]

#SORU 6
result = df.groupby("Ram")["Price_TL"].mean()

#SORU 7
df["Touchscreen"] = df["ScreenResolution"].str.contains("Touchscreen",case=False,na=False).astype(int)

#SORU 8
df["IPS"] = df["ScreenResolution"].str.contains("IPS",case=False,na=False).astype(int)

#SORU 9
df["Cpu_Speed"] = df["Cpu"].str.split(" ").str[-1]

#SORU 10
df["Resolution"] = df["ScreenResolution"].str.split(" ").str[-1]

#SORU 11
result = df[df["Memory"].str.contains("ssd",case=False,na=False)]["Price_TL"].mean()

#SORU 12
def grupla(x):
    if "windows" in x.lower():
        return "Windows"
    elif "macos" and "mac" in x.lower():
        return "Mac"
    else:
        return "Others"
    
df["OpSys"] = df["OpSys"].apply(grupla).head(20)

result = df.groupby("OpSys")["Price_TL"].mean()


print(result)