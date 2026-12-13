import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
import os

print(os.path.exists("hr_cleaned.csv"))
df = pd.read_csv("hr_cleaned.csv")    #importing the dataset 

print(df.shape)
print(df["attrition"].value_counts())

# attrition_rate = (df["attrition"].eq("Yes").sum() / len(df)) * 100
# print(attrition_rate)

df["attrition"] = df["attrition"].str.strip().str.lower()    #turning values into lowercase

print(df["department"].value_counts()) 

print(df.loc[df["attrition"] == "yes", "department"].value_counts())  

print(df.groupby("department")["employeeid"].count())   

print(df[df["attrition"] == "yes"].groupby("department")["employeeid"].count())   

department_summary = df.groupby("department")["employeeid"].count().reset_index(name="total_employees")    
print(department_summary)

left_summary = df.loc[df["attrition"] == "yes"].groupby("department")["employeeid"].count().reset_index(name="employees_left")   
print(left_summary)

department_summary = department_summary.merge(left_summary, on="department")  
print(department_summary)

department_summary["attrition_rate"] = department_summary["employees_left"] / department_summary["total_employees"] * 100 
print(department_summary)
print(department_summary["attrition_rate"].round(1))  

#_____________________________________$ details for visualization  $____________________________

#----------------------------$ gathering information for visualization $----------------------------
print(department_summary) 
print(df["department"].value_counts())  
print(department_summary[["department", "attrition_rate"]])  

print("/n",df["overtime"].value_counts(dropna=False))
print(df[df["attrition"]=="yes"]["overtime"].value_counts())
print(df.loc[df["attrition"] == "yes", "overtime"].value_counts())

#creating a summary of total employees for each overtime category
overtime_summary = df.groupby("overtime")["employeeid"].count().reset_index(name="total_employees")
print(overtime_summary)

# Creating a summary of employees who left for each overtime category
left_overtime = (df.loc[df["attrition"] == "yes"].groupby("overtime")["employeeid"].count().reset_index(name="employees_left"))
print(left_overtime)

#----merging the two dataframes to get the final summary----
final_summary = overtime_summary.merge(left_overtime,on="overtime")
print(final_summary)

#-----------------------------$ automating $----------------
final_summary=final_summary["employees_left"]/final_summary["total_employees"]*100
print(final_summary)

#____________________________$ job satisfaction vs attrition $___________________________

# print(df.groupby("jobsatisfaction")["attrition"].count())
# print(df.loc[df["attrition"] == "yes"]["jobsatisfaction"].value_counts().sort_index()) 
left_count=df[df["attrition"]=="yes"].groupby("jobsatisfaction")["employeeid"].count()
total_count=df.groupby("jobsatisfaction")["employeeid"].count()
attrition_rate=left_count/total_count*100
print(attrition_rate)


#________________ $ Job role analysis on attrition $____________
total_employees=df.groupby("jobrole")["employeeid"].count()
employees_left=df.loc[df["attrition"]=="yes","jobrole"].value_counts()
attrition_rate2=employees_left/total_employees*100
print(attrition_rate2.round(2))

#____________________ $ Business travel vs attrition $____________________
total_travels=df.groupby("businesstravel")["employeeid"].count()
employees_left=df.loc[df["attrition"]=="yes","businesstravel"].value_counts()
attrition_rate3=employees_left/total_travels*100
print(attrition_rate3.round(2))

#__________________ $ age division analysis vs attrition  $__________________

df["age_group"] = pd.cut(df["age"], bins=[0,25,35,45,55,100], labels=["under 25","25-34","35-44","45-54","55 and above"])

employees_left = (df.loc[df["attrition"] == "yes", "age_group"].value_counts().sort_index())
print(employees_left)

total_employees = (df.groupby("age_group")["employeeid"].count())
print(total_employees)

age_attrition_rate = (employees_left / total_employees * 100)
print(age_attrition_rate.round(2))

# print(df[["age", "age_group"]].head(10))
# print(df["age_group"].value_counts().sort_index())

#______________________$ overtime attrition $___________________________
total_employees = df.groupby("overtime")["employeeid"].count()

val_counts = df.loc[df["attrition"]=="yes","overtime"].value_counts()

overtime_rate= val_counts/total_employees*100
print(overtime_rate.round(2))

#____________________$ ploting  bars/visualization $______________ 

#subplot plotting
import matplotlib.pyplot as plt
plt.figure(figsize=(14,10))

#department visualization-barchart
plt.subplot(2, 2, 1)
bars=plt.bar(department_summary["department"], department_summary["attrition_rate"])
plt.title("Attrition Rate by Department")  
plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")    

# overtime visualization-barchart
plt.subplot(2, 2, 2)
bars=plt.bar(overtime_rate.index, overtime_rate.values)
plt.title("Attrition Rate by Overtime")
plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")

#job satisfaction visualization-barchart
plt.subplot(2, 2, 3)
bars=plt.bar(attrition_rate.index, attrition_rate.values)
plt.title("Attrition Rate by Job Satisfaction")
plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.xlabel("Job Satisfaction")
plt.xticks([1, 2, 3, 4])
plt.ylabel("Attrition Rate (%)")

# age group division/visualization    
df["age_group"] = pd.cut(df["age"], 
                         bins=[18, 25, 35, 45, 55, float("inf")], 
                         labels=["18-24", "25-34", "35-44", "45-54", "55+"], 
                         right=False)
print(df["age_group"].value_counts(dropna=False))
total_employees=df.groupby("age_group")["employeeid"].count()
employees_left=df.loc[df["attrition"]=="yes","age_group"].value_counts().sort_index()
age_attrition_rate=(employees_left/total_employees*100).round(2)
print(age_attrition_rate)

#visulization of age group vs attrition
plt.subplot(2, 2, 4)   #(rows, columns, position)
bars=plt.bar(age_attrition_rate.index, age_attrition_rate.values)
plt.title("Attrition Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Attrition Rate (%)")

#multi column grouping 
total_employees=df.groupby(["overtime", "jobsatisfaction"])["employeeid"].count()
employees_left = df[df["attrition"] == "yes"].groupby(["overtime", "jobsatisfaction"])["employeeid"].count()
multi_attrition_rate = (employees_left / total_employees * 100).round(2)
print(multi_attrition_rate)

#heat map visualization(a map that show the relationship between two variables)
combined_rate = (df.groupby(["age_group", "overtime"])["employeeid"].count())
heatmap_data =combined_rate.unstack()
print(heatmap_data.round(2))
sns.heatmap(heatmap_data, annot=True, fmt=".2f", cmap="Reds")
plt.title("Attrition by Overtime and Job Satisfaction")

print(df.shape)
print(df.duplicated().sum())
print(df["attrition"].value_counts())
print(df["age_group"].isnull().sum())

#parameters for the above code
plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.tight_layout()
plt.show()

plt.savefig("hr_attrition_analysis.png", dpi=300, bbox_inches="tight")
print("printed successfully")