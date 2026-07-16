# ============================================================
# Project 9: AI Use-Case Design
# AI-Powered Customer Churn Prevention System
# ============================================================

# Import required libraries
import pandas as pd

# ------------------------------------------------------------
# Step 1: Load the Dataset
# ------------------------------------------------------------

print("=" * 60)
print("      AI USE-CASE DESIGN - CUSTOMER CHURN")
print("=" * 60)

print("\nLoading Bank Customer Churn Dataset...\n")

# Read the CSV file
df = pd.read_csv("data/Bank Customer Churn Prediction.csv")

print("✅ Dataset loaded successfully!\n")

# ------------------------------------------------------------
# Step 2: Explore the Dataset
# ------------------------------------------------------------

print("\nDataset Information")
print("-" * 60)

# Number of rows and columns
print(f"Number of Rows    : {df.shape[0]}")
print(f"Number of Columns : {df.shape[1]}")

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

#step 3 
print("\nAI Readiness Assessment")
print("-" * 60)

# Check missing values
missing_values = df.isnull().sum()

print("\nMissing Values:")
print(missing_values)

# Check duplicate rows
duplicate_rows = df.duplicated().sum()
print(f"\nDuplicate Rows : {duplicate_rows}")

# Display data types
print("\nData Types:")
print(df.dtypes)

# Check whether the target column exists
target_column = "churn"

if target_column in df.columns:
    print(f"\n✅ Target Column Found : '{target_column}'")
else:
    print(f"\n❌ Target Column '{target_column}' Not Found")


# ------------------------------------------------------------
# Step 4: AI Feasibility Assessment
# ------------------------------------------------------------

print("\nAI Feasibility Assessment")
print("-" * 60)

# Store the results in a dictionary
ai_assessment = {}

# Dataset Size
if df.shape[0] >= 1000:
    ai_assessment["Dataset Size"] = "Suitable"
else:
    ai_assessment["Dataset Size"] = "Too Small"

# Missing Values
if missing_values.sum() == 0:
    ai_assessment["Missing Values"] = "No Missing Values"
else:
    ai_assessment["Missing Values"] = "Needs Data Cleaning"

# Duplicate Records
if duplicate_rows == 0:
    ai_assessment["Duplicate Records"] = "No Duplicates"
else:
    ai_assessment["Duplicate Records"] = "Duplicates Found"

# Target Column
if target_column in df.columns:
    ai_assessment["Target Column"] = "Available"
else:
    ai_assessment["Target Column"] = "Missing"

# Structured Data
ai_assessment["Dataset Type"] = "Structured Tabular Data"

# ML Approach
if target_column in df.columns:
    ai_assessment["Problem Type"] = "Classification"
    ai_assessment["Recommended AI"] = "Supervised Machine Learning"
else:
    ai_assessment["Problem Type"] = "Clustering"
    ai_assessment["Recommended AI"] = "Unsupervised Machine Learning"

# Overall Decision
if (
    df.shape[0] >= 1000
    and missing_values.sum() == 0
    and duplicate_rows == 0
    and target_column in df.columns
):
    ai_assessment["Overall Status"] = "AI Solution Recommended"
else:
    ai_assessment["Overall Status"] = "Dataset Needs Improvement"

# Print the assessment
for key, value in ai_assessment.items():
    print(f"{key:<22}: {value}")


# ------------------------------------------------------------
# Step 5: Generate AI Use Case Report
# ------------------------------------------------------------

print("\nGenerating AI Use Case Report...")
print("-" * 60)

report = f"""
============================================================
            AI USE CASE DESIGN REPORT
============================================================

Business Problem
----------------
Banks lose valuable customers every year due to customer churn.
Identifying customers who are likely to leave helps the bank
take preventive actions and improve customer retention.

Business Objective
------------------
Develop an AI-powered solution that predicts customers who are
at high risk of churning so the bank can provide personalized
retention strategies.

Dataset Summary
---------------
Total Customers      : {df.shape[0]}
Total Features       : {df.shape[1]}
Target Column        : {target_column}
Missing Values       : {missing_values.sum()}
Duplicate Records    : {duplicate_rows}

Required Data
-------------
• Customer Demographics
• Credit Score
• Country
• Gender
• Age
• Tenure
• Account Balance
• Number of Products
• Credit Card Status
• Active Membership
• Estimated Salary

Recommended AI Approach
-----------------------
Supervised Machine Learning (Classification)

Possible Algorithms
-------------------
• Logistic Regression
• Decision Tree
• Random Forest
• XGBoost (Future Improvement)

Expected AI Output
------------------
For every customer, the AI system predicts:

• Churn Probability
• High / Medium / Low Risk
• Customers needing immediate attention

Business Benefits
-----------------
• Reduce customer churn
• Improve customer retention
• Increase customer lifetime value
• Better marketing decisions
• Reduce operational cost

Potential Risks
---------------
• Biased historical data
• Incorrect predictions
• Data privacy concerns
• Model performance may decline over time

Ethical Considerations
----------------------
• Protect customer privacy
• Ensure fair predictions
• Avoid discrimination
• Use customer data responsibly

Overall Assessment
------------------
{ai_assessment["Overall Status"]}

============================================================
End of Report
============================================================
"""


# Save the report

with open("output/ai_use_case_report.txt", "w") as file:
    file.write(report)

print("✅ AI Use Case Report saved successfully!")



# ------------------------------------------------------------
# Step 6: Project Summary
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("PROJECT SUMMARY")
print("=" * 60)

print(f"Dataset               : Bank Customer Churn")
print(f"Customers             : {df.shape[0]}")
print(f"Features              : {df.shape[1]}")
print(f"Recommended AI        : {ai_assessment['Recommended AI']}")
print(f"Project Status        : {ai_assessment['Overall Status']}")

print("\n🎉 Project 9 completed successfully!")