import pandas as pd 

e_com = pd.read_csv("ecommerce_raw.csv")
print("ORIGINAL DATA :")
print(e_com)

print("*****************************************")
print("Shape of original data:")
print(e_com.shape)

print("*****************************************")
print("Information of original data:")
print(e_com.info())

print("*****************************************")
print("Missing values of original data:")
print(e_com.isnull().sum())
print("*****************************************")


# print("------------------------------------------------------------------------------------------------------------------")

# # # create a copy of original data 
e_com_working = e_com.copy()


print("*****************************************")
print("copy data shape:")
print(e_com_working.shape)
print("------------------------------------------------------------------------------------------------------------------")


# find missing values 
print("missing values in copy data :")
print(e_com_working.isnull().sum())
print("*****************************************")

# # find rows containing missing values 
missing_rows = e_com_working[e_com_working.isnull().any(axis=1)]
print("rows containing missing values :")
print(missing_rows)

missing_rows.to_csv("missing_values_reports.csv",index=False)
print("*****************************************")


# # # count duplicate rows in copied data
duplicate_count = e_com_working.duplicated().sum()
print("count duplicate rows :")
print(duplicate_count)
print("------------------------------------------------------------------------------------------------------------------")

# display duplicate rows in copied data
duplicate_row = e_com_working[e_com_working.duplicated()]
print("duplicate rows")
print(duplicate_row)

duplicate_row.to_csv("duplicate rows report.csv",index=False)
print("*****************************************")

e_com_working = e_com_working.drop_duplicates()
print("shape after removing duplicates :")
print(e_com_working.shape)
print("*****************************************")
print("after removing duplicate")
print(e_com_working.duplicated().sum())
print("*****************************************")
print("------------------------------------------------------------------------------------------------------------------")


print("original unchanged data shape :")
print(e_com.shape)
print("*****************************************")

e_com_working.to_csv("e_com_working after duplicate removal.csv",index=False)
print("currently working copy saved successfully !!!")

print("------------------------------------------------------------------------------------------------------------------")

print("missing values after removing duplicate :")
print(e_com_working.isnull().sum())

print("*****************************************")
missing_rows = e_com_working[e_com_working.isnull().any(axis=1)]
print(missing_rows)
missing_rows.to_csv("missing_values_reports.csv",index=False)

# print("------------------------------------------------------------------------------------------------------------------")



# # missing values repair

e_com_working.loc[e_com_working["Order ID"] =="ORD-1004","Customer ID"] = "Unknown"
print(e_com_working[e_com_working["Order ID"] == "ORD-1004"])
print("*****************************************")


print(e_com_working[e_com_working["Order ID"] == "ORD-1009"])
print(e_com_working[e_com_working["Customer ID"] == "CUST-115"])
print("*****************************************")


e_com_working.loc[e_com_working["Order ID"] =="ORD-1015","Unit Price"] = 120
print(e_com_working[e_com_working["Order ID"] == "ORD-1015"])
print("*****************************************")


print(e_com_working[e_com_working["Order ID"] == "ORD-1022"].T)
print(e_com_working[e_com_working["Customer ID"] == "Customer ID"])
print(e_com_working[e_com_working["Customer ID"] == "CUST-103"])
print("*****************************************")


print(e_com_working[e_com_working["Order ID"] == "ORD-1030"].T)
print(e_com_working[e_com_working["Customer ID"] == "CUST-110"][["Order ID", "Customer ID", "Payment Mode"]])
print("*****************************************")


print(e_com_working[e_com_working["Order ID"] == "ORD-1038"].T)
print(e_com_working[e_com_working["Customer ID"] == "CUST-1018"][["Order ID", "Product Name", "Quantity"]])
print("*****************************************")


print(e_com_working[e_com_working["Order ID"] == "ORD-1045"].T)
e_com_working.loc[e_com_working["Order ID"] == "ORD-1045","Quantity"] = 1
print(e_com_working[e_com_working["Order ID"] == "ORD-1045"])
print("*****************************************")


print(e_com_working[e_com_working["Order ID"] == "ORD-1053"].T)
print(e_com_working[e_com_working["Customer ID"] == "CUST-123"][["Order ID", "Order Date", "Delivery Status"]])
print("*****************************************")

# print("------------------------------------------------------------------------------------------------------------------")


print("Final Dataset Shape:", 
      e_com_working.shape)

print("Missing Values:")
print(e_com_working.isnull().sum())

print("Duplicate Rows:")
print(e_com_working.duplicated().sum())

print(e_com_working.isnull().sum())

# print("------------------------------------------------------------------------------------------------------------------")

print(e_com_working.describe())

print(e_com_working[e_com_working["Quantity"] < 0]
    [["Order ID", "Customer ID", "Quantity", "Unit Price", "Total Amount"]])

print("------------------------------------------------------------------------------------------------------------------")

print(e_com_working[e_com_working["Quantity"] < 0]
    [["Order ID", "Product Name", "Quantity", "Total Amount", "Delivery Status",]])
print("*****************************************")


Negative_order = e_com_working[e_com_working["Quantity"] < 0]
Negative_order.to_csv("Negative_Quantity_report.csv",index=False)
print("negative report save")
print("------------------------------------------------------------------------------------------------------------------")



e_com_working.to_csv("e_com_working data cleaned.csv",index=False)
print("cleaned data saved successfully!!!")

print("------------------------------------------------------------------------------------------------------------------")



e_com_working["Delivery Status"] = (e_com_working["Delivery Status"].str.title())
print("------------------------------------------------------------------------------------------------------------------")



# # Exploratory Data analytics (EDA) process

print(e_com_working["Delivery Status"].unique())
print(e_com_working["Delivery Status"].value_counts(dropna=False))
print("------------------------------------------------------------------------------------------------------------------")


print("Total Ordes:", e_com_working["Order ID"].nunique())
print("------------------------------------------------------------------------------------------------------------------")


print("Total Sales: ", e_com_working["Total Amount"].sum())
print("------------------------------------------------------------------------------------------------------------------")


Category_sales = e_com_working.groupby("Category")["Total Amount"].sum()
print("Category wise sales:",(Category_sales))
print("------------------------------------------------------------------------------------------------------------------")


City_sales = e_com_working.groupby("City/Region")["Total Amount"].sum()
print("City wise sales:",(City_sales))
print("------------------------------------------------------------------------------------------------------------------")

Payment_analysis = e_com_working["Payment Mode"].value_counts()
print("payment mode analysis:",(Payment_analysis))
print("------------------------------------------------------------------------------------------------------------------")


Product_sales = e_com_working.groupby("Product Name")["Total Amount"].sum()
print("product wise sales:",(Product_sales))
print("------------------------------------------------------------------------------------------------------------------")

Quantity_analysis = e_com_working.groupby("Product Name")["Quantity"].sum()
print("product wise quantity:",(Quantity_analysis))
print("------------------------------------------------------------------------------------------------------------------")


# e_com_working.to_csv("e_com_working data cleaned.csv",index=False)
# print("cleaned data saved successfully!!!")

