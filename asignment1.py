import numpy as np
import pandas as pd
import matplotlib.pyplot as plt




df = pd.read_csv("fsd.csv")


print(df)

df["price_type"] = np.where(df["UnitPrice"]<2,"cheap", "avarage")

df["price_type"] = np.where(df["UnitPrice"]>3,"expensive", df["price_type"])




print(df)

total_quantity = df["Quantity"].sum()

# df["%Quantity"] = (df["Quantity"] / total_quantity) * 100

# print(df["%Quantity"])


def quantity_percent(q):
    return (q / total_quantity) * 100

df["%Quantity"] = df["Quantity"].apply(quantity_percent)
print(df["%Quantity"])


df2 = df[["Product","%Quantity"]]

print(df2)

plt.figure(figsize=(15,10))
plt.bar(df2['Product'],df2["%Quantity"])
plt.xlabel('Product')

plt.ylabel('%Quantity')
plt.title('Product vs %Quantity')
plt.show()