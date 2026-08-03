import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import zscore

# Load Dataset
df = pd.read_csv("dataset.csv")

# Function 1 : Display Dataset
def display_dataset():
    print("\n========== FIRST 10 ROWS ==========")
    print(df.head(10))

# Function 2 : Missing Values
def check_missing():
    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

# Function 3 : Mean Imputation
def mean_imputation():

    temp = df.copy()

    # Create missing values for demonstration
    temp.loc[2, "Attendance (%)"] = np.nan
    temp.loc[5, "Attendance (%)"] = np.nan

    print("\nBefore Mean Imputation")
    print(temp["Attendance (%)"].isnull().sum())

    temp["Attendance (%)"] = temp["Attendance (%)"].fillna(
        temp["Attendance (%)"].mean()
    )

    print("\nAfter Mean Imputation")
    print(temp["Attendance (%)"].isnull().sum())

    print(temp[["Student_Name","Attendance (%)"]].head(10))

# Function 4 : Median Imputation
def median_imputation():

    temp = df.copy()

    temp.loc[3, "Internal_Marks"] = np.nan
    temp.loc[6, "Internal_Marks"] = np.nan

    print("\nBefore Median Imputation")
    print(temp["Internal_Marks"].isnull().sum())

    temp["Internal_Marks"] = temp["Internal_Marks"].fillna(
        temp["Internal_Marks"].median()
    )

    print("\nAfter Median Imputation")
    print(temp["Internal_Marks"].isnull().sum())

    print(temp[["Student_Name","Internal_Marks"]].head(10))

# Function 5 : Z Score Outlier
def zscore_method():

    temp = df.copy()

    z = np.abs(zscore(temp["Total_Marks"]))

    clean = temp[z < 3]

    print("\nOriginal Rows :", len(temp))
    print("Rows after Z Score :", len(clean))

# Function 6 : IQR Method
def iqr_method():

    temp = df.copy()

    Q1 = temp["Total_Marks"].quantile(0.25)
    Q3 = temp["Total_Marks"].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    clean = temp[
        (temp["Total_Marks"] >= lower) &
        (temp["Total_Marks"] <= upper)
    ]

    print("\nOriginal Rows :", len(temp))
    print("Rows after IQR :", len(clean))

# Function 7 : Box Plot
def box_plot():

    plt.figure(figsize=(6,5))

    plt.boxplot(df["Total_Marks"])

    plt.title("Box Plot of Total Marks")

    plt.ylabel("Marks")

    plt.show()

# Function 8 : Histogram
def histogram():

    plt.figure(figsize=(6,5))

    plt.hist(df["Total_Marks"], bins=10)

    plt.title("Histogram of Total Marks")

    plt.xlabel("Marks")

    plt.ylabel("Frequency")

    plt.show()

# Menu

while True:

    print("     EXPERIMENT 2 : DATA PREPROCESSING")

    print("1. Display Dataset")
    print("2. Check Missing Values")
    print("3. Mean Imputation")
    print("4. Median Imputation")
    print("5. Z Score Outlier Removal")
    print("6. IQR Outlier Removal")
    print("7. Box Plot")
    print("8. Histogram")
    print("9. Exit")


    choice = input("Enter Choice : ")

    if choice == "1":
        display_dataset()

    elif choice == "2":
        check_missing()

    elif choice == "3":
        mean_imputation()

    elif choice == "4":
        median_imputation()

    elif choice == "5":
        zscore_method()

    elif choice == "6":
        iqr_method()

    elif choice == "7":
        box_plot()

    elif choice == "8":
        histogram()

    elif choice == "9":
        print("\nExperiment Completed Successfully.")
        break

    else:
        print("\nInvalid Choice! Please Enter 1 to 9.")
