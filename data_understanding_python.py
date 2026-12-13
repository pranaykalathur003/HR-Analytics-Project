import pandas as pd
df = pd.read_csv("C:\\Users\\kalat\\Downloads\\HR_Analytics_Project_2_Raw_Dirty.csv")  

""""_________  $ "basic details to check when a dataset is provided (understanding data)" $ ___________"""
print(df.to_string())
print(df.size)   #to find the total no.of elements
print(df.shape)   # to find the total columns and rows   #instead use info  
print(df.info)
print(df.nunique())      #how many unique values are present in a column or across the whole DataFrame.
print(df.isnull().sum())
print(df.duplicated().sum()) 
print(df.describe())    #gives basic details like mean,median,std,min,max,25%,50%,75% of numerical columns
print(df.dtypes)   #to find the data types of each column
# print(df.columns)   #to find the column names
print(df.head())   #to see the first 5 rows of the dataset
print(df.tail())   #to see the last 5 rows of the dataset
print(df.sample(5))   #to see 5 random rows of the dataset
print(df["Attrition"].value_counts())   #to see the count of each unique value in a column
print(df["Attrition"])          # to call a column from the dataset
print(df.select_dtypes(include="number"))        # shows the data--------------------------------
print(df.select_dtypes(include="number").columns) # shows only column names
print(df.select_dtypes(include="number").dtypes)  # shows column names + dtype
print(df.select_dtypes(include="object").nunique()) # to see the count of each unique value in a column including NaN values
print(df["Attrition"].value_counts())    # to see the count of each unique value in a column

print(df["Attrition"].value_counts(normalize=True) * 100) # to see the percentage of each unique value in a column
print(df.select_dtypes(include=["object","number"]).columns)  #to see the column names of object and number data types


for i in (df.select_dtypes(include="object").columns):
    print("\n",i)
    print(df[i].value_counts(dropna=False))   #to see the count of each unique value in a column including NaN values


for i in (df.select_dtypes(include="object").columns):
    print("\n",i)
    print(df[i].nunique())   #to see the count of each unique value in a column including NaN values
for col in ["BusinessTravel", "Department", "Gender", "OverTime"]:
    print("\n", col)
    print(df[col].value_counts(dropna=False))

print(df[(df["Age"]>18) & (df["Age"]<65)])   # to see the rows where age is greater than 18 and less than 60
print(df[(df["Age"]>18) & (df["Age"]<65)].shape)  
print(df.loc[(df["Age"] < 18) | (df["Age"] > 65), ["EmployeeID", "Age", "Attrition"]])
print(df.loc[
    df["Age"].isin([-5, 0, 67, 75, 120]),
    ["EmployeeID", "Age", "Department", "JobRole", "MonthlyIncome", "TotalWorkingYears", "YearsAtCompany", "Attrition"]
])                                      

print(pd.crosstab(df["Department"], df["JobRole"]))
print(df.pivot_table(index="Department", columns="JobRole", aggfunc="size", fill_value=0))  #creates a comparison table
print(df.groupby("JobRole")["Department"].unique())

print(df["Age"].value_counts(dropna=False))
