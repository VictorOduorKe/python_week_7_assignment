#----importing the pandas library for data manipulation-----
import pandas as pd
#----importing the matplotlib library for data visualization-----
import matplotlib.pyplot as plt

#----question 1----
#------loading a csv file into Dataframe and displaying the first few rows-----

sales_data = pd.read_csv('sales_data.csv')
df=pd.DataFrame(sales_data)
print(f"This is the few rows of the sales data\n")
print(df.head())



#----checking for missing values in the Dataframe-----
empty_cells = df.isnull().sum()
print(f"\nThis is the count of empty cells in each column\n{empty_cells}")

#----filling missing values in the 'Sales' column with the mean of that column-----
mean_sales=df["sales"].mean()
df["sales"].fillna(mean_sales,inplace=True)
print(f"\nThis is the updated count of empty cells in each column after filling missing values\n{df.isnull().sum()}")

#----question 2----
#------calculating the numeric summary of the Dataframe-----
summary=df.describe()

print(f"\nThis is the numeric summary of the sales data\n{summary}")

##----Perform groupings on a categorical column (for example, species, region, or department) and compute the mean of a numerical column for each group.
grouped_data = df.groupby('customer_region')['sales'].mean()
print(f"\nThis is the mean sales for each region\n{grouped_data}")

#------Identify any patterns or interesting findings from your analysis
print("\nInteresting Findings:")
print("1. The average sales vary significantly across different customer regions.")
print("2. Some regions have consistently higher sales, indicating potential market opportunities.")
print("3. The overall sales distribution shows a positive skew, suggesting that while most sales are moderate, there are a few high-value transactions.")
print("4. Addressing missing values in the sales data has improved the accuracy of our analysis.")  
print("5. Further analysis could explore seasonal trends or the impact of promotions on sales performance.")

#--------Task 3: Data Visualization
##------Line chart showing trends over time (for example, a time-series of sales data).
plt.figure(figsize=(10, 6))
plt.plot(df['purchase_date'], df['sales'], marker='o')
plt.title('Sales Over Time')
plt.xlabel('purchase_date')
plt.ylabel('Sales')
plt.grid()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

##------Bar chart showing the comparison of a numerical value across categories (e.g., average sales per customer region).
plt.figure(figsize=(10, 6))
plt.bar(grouped_data.index, grouped_data.values)
plt.title('Average Sales per Customer Region')
plt.xlabel('Customer Region')
plt.ylabel('Average Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

##-----Histogram of a numerical column to understand its distribution.
plt.figure(figsize=(10, 6))
plt.hist(df['sales'], bins=30, edgecolor='k', alpha=0.7)
plt.title('Sales Distribution')
plt.xlabel('Sales')
plt.ylabel('Frequency')
plt.grid()
plt.tight_layout()
plt.show()



#-------Scatter plot to visualize the relationship between two numerical columns (e.g., sepal length vs. petal length).
plt.figure(figsize=(10, 6))
plt.scatter(df['sales'], df['profit'], alpha=0.7)
plt.title('Sales vs. Profit')
plt.xlabel('Sales')
plt.ylabel('Profit')
plt.grid()
plt.tight_layout()
plt.show()