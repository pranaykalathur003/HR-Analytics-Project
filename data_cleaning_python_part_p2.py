import pandas as pd 
import numpy as np

df=pd.read_csv("C:\\Users\\kalat\\Downloads\\HR_Analytics_Project_2_Raw_Dirty.csv") #import the data 

#_______________________________________ $ "data cleaning/handling" $________________________________________

clean_df=df.drop_duplicates()       #drop duplicates
print(clean_df.shape)               #shape of the dataset
print(clean_df.duplicated().sum())  #sum of duplicated values
clean_df["Department"] = clean_df["Department"].str.strip().replace({        
    "Sales": "sales",
    "SALES": "sales",
    "Human resources": "Human Resources"})           #changes the names for convenience
print(clean_df["Department"].value_counts(dropna=False))   #checking the no.of departments
print(clean_df["Department"].unique())
clean_df["Gender"]=clean_df["Gender"].str.strip().replace(
    {"M":"male",
     "F":"female",
     "Male":"male",
     "Female":"female"})  #changes the names for convenience
print(clean_df["Gender"].unique())
print(clean_df["Gender"].value_counts(dropna=False))
clean_df["BusinessTravel"] = (clean_df["BusinessTravel"].str.strip().str.lower().replace({
        "travel rarely": "travel_rarely",
        "travel frequently": "travel_frequently",
        "non-travel": "non_travel"}))
print(clean_df["BusinessTravel"].unique())
print(clean_df["BusinessTravel"].value_counts(dropna=False))
clean_df["OverTime"]=clean_df["OverTime"].str.strip().str.lower().replace(
                    {"yes":"yes",
                     "no":"no",
                     "N":"no",
                     "Y":"yes",
                     "y":"yes",
                     "n":"no"})
print(clean_df["OverTime"].unique())
print(clean_df["OverTime"].value_counts(dropna=False)) 
clean_df.columns = clean_df.columns.str.lower()
print(clean_df["overtime"].unique())

# ------------------------- $ validating records $---------------------

#---------------------$ validating the age column for invalid values $-------------------
print(clean_df[(clean_df["age"] <18) | (clean_df["age"] >65)])           #these are the records we need to cross check and verify!
clean_df.loc[clean_df["age"].isin([-5,0,120]),"age"]=float("nan")  #replacing the invalid age values with NaN
print(clean_df[clean_df["age"].isna()]) #to print where the age values are nan!
print(clean_df.loc[clean_df["employeeid"].isin([10422,10853,11204,10640,11020]),["employeeid","age"]])

#___________________________ $ validatinng the distance from home column for invalid values $___________________________


print("\n",clean_df["distancefromhome"].describe())    

print(clean_df.loc[(clean_df["distancefromhome"]<0) | (clean_df["distancefromhome"]>100)
             ,["employeeid","distancefromhome","department","attrition"]])            #finding invalid distance values

clean_df.loc[clean_df["distancefromhome"]<0,"distancefromhome"]=float("nan")  #replacing the invalid distance values with NaN
clean_df.loc[
    clean_df["distancefromhome"].isin([150, 250]),
    ["employeeid", "distancefromhome", "department", "attrition"]]                #validating values above 100

print(clean_df["distancefromhome"].isna().sum())

print("\n",clean_df.loc[clean_df["distancefromhome"]<0,"distancefromhome"].values.sum())  #to check if any distance values are less than 0
print("\n",clean_df["distancefromhome"].describe())
print("\n",clean_df["distancefromhome"].isna().sum())

print(clean_df.isnull().sum()[clean_df.isnull().sum()>0])   #To count the null values in each column   

print(clean_df["monthlyincome"].describe())   #to check the monthly income column for invalid values
print(clean_df.loc[
    clean_df["monthlyincome"].isna(),
    ["employeeid", "department", "jobrole", "joblevel", "attrition"]])

print(clean_df.loc[
    (clean_df["jobrole"] == "Sales Executive") &(clean_df["joblevel"] == 3),
    ["employeeid", "monthlyincome", "jobrole", "joblevel"]].sort_values("monthlyincome")) #checking their collegues of same lvl has same salaries 
print(clean_df.loc[
    clean_df["employeeid"] == 10562,
    ["employeeid", "monthlyincome", "jobrole", "joblevel"]]) 

clean_df["income_review"]="no"
clean_df.loc[clean_df["monthlyincome"]==250,"income_review"]="unusually low income"
print(clean_df["income_review"])

print(clean_df.loc[
    clean_df["income_review"] != "No",
    ["employeeid", "monthlyincome", "jobrole", "joblevel", "income_review"]])
print(clean_df.loc[
    clean_df["monthlyincome"].isna(),
    ["employeeid", "jobrole", "joblevel", "attrition","income_review"]])


print(clean_df["jobsatisfaction"].value_counts(dropna=False).sort_index())
print(clean_df["worklifebalance"].value_counts(dropna=False).sort_index())
print(clean_df["yearsatcompany"].describe())
print(clean_df.loc[clean_df["yearsatcompany"] < 0,
    ["employeeid", "yearsatcompany", "totalworkingyears", "attrition"]])

missing = clean_df.isnull().sum()
print(missing[missing > 0].sort_values(ascending=False))
print(clean_df.shape)
print(clean_df.duplicated().sum())
print(clean_df.loc[
    clean_df["income_review"] != "no",
    ["employeeid", "monthlyincome", "income_review"]])

print(clean_df.shape)
clean_df.to_csv("hr_cleaned.csv", index=False)       #converting the code into csv file
print("succesfully saved ")    


import os
print(os.getcwd())
print(os.path.exists("hr_cleaned.csv"))   #checking if the file exists 