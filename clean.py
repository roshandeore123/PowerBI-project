#cleaning sales data for creating dashboard

import pandas as pd

df = pd.read_excel("C:\\Users\\dell\\Downloads\\SalesProject.xlsx")
#df.head()

df.info()

#check for null values
print (df.isnull().sum())

#customer data cleaning(df)
customer_df =df[[ 'Customer ID', 'Customer Name'  , 'Segment'  , 'Country' , 'City' , 'State' , 'Postal Code', 'Region' ]] 
customer_df = customer_df.drop_duplicates(subset=['Customer ID'])
customer_df.info()


#product data cleaning(df)
product_df = df[['Product ID', 'Category', 'Sub-Category', 'Product Name']]
product_df = product_df.drop_duplicates(subset=['Product ID'])
product_df.info()

#sales data cleaning(df)
sales_df = df[['Row ID', 'Order ID', 'Order Date', 'Ship Date', 'Customer ID', 'Product ID', 'Sales', 'Quantity', 'Discount', 'Profit']]
#remove outiers from sales data
sales_df = sales_df[(sales_df['Sales'] > 10) & (sales_df['Sales'] < 100000)]
sales_df.info()



#load it to excel file
with pd.ExcelWriter("C:\\Users\\dell\\OneDrive\\Desktop\\dashboard project\\cleaned_data.xlsx",engine = "xlsxwriter") as writer:
    customer_df.to_excel(writer, sheet_name='Customers ',index=False)
    product_df.to_excel(writer, sheet_name='Products',index=False)
    sales_df.to_excel(writer, sheet_name='Orders',index=False)

    print("created successfully ")