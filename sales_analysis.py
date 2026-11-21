import pandas as pd
print(pd.__version__)
print("pandas is installed and working correctly.")
sales_data = {
    "product": ["A", "B", "C"],
    "sales": [100, 200, 300],

}
df = pd.DataFrame(sales_data)
print(df)