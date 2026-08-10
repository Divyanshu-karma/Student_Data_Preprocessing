import pandas as pd

# Load Dataset
df = pd.read_csv("dataset.csv")

# Function 1 - Display Dataset Information
def dataset_info():
    print("\nDATASET INFORMATION ")
    print(df.info())

# Function 2 - Check Missing Values
def missing_values():
    print("\nMISSING VALUES")
    print(df.isnull().sum())

# Function 3 - Statistical Summary
def statistical_summary():
    print("\nSTATISTICAL SUMMARY")
    print(df.describe())

# Function 4 - Top 5 Students
def top_students():
    print("\nTOP 5 STUDENTS")
    top = df.nlargest(5, "Total_Marks")
    print(top[["Student_ID","Student_Name","Total_Marks","Grade"]])

# Function 5 - Grade Count
def grade_count():
    print("\nSTUDENTS IN EACH GRADE")
    print(df["Grade"].value_counts())

while True:
    print("STUDENT DATA ANALYSIS SYSTEM")
    print("1. Display Dataset Information")
    print("2. Check Missing Values")
    print("3. Statistical Summary")
    print("4. Show Top 5 Students")
    print("5. Grade Wise Student Count")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        dataset_info()

    elif choice == "2":
        missing_values()

    elif choice == "3":
        statistical_summary()

    elif choice == "4":
        top_students()

    elif choice == "5":
        grade_count()

    elif choice == "6":
        print("\nProgram Closed Successfully.")
        break

    else:
        print("\nInvalid Choice! Please Enter a Number Between 1 and 6.")
