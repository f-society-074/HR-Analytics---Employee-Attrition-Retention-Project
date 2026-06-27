import pandas as pd
import numpy as np

# 1. Read datacls
df = pd.read_csv(r"c:/Users/me410/OneDrive/Desktop/HR-Analytics-Project/HR-Employee.csv")

# 2. Quick overview: shape and info
print("--- Data shape (Rows, Columns) ---")
print(df.shape)
print("\n--- Column names and types ---")
print(df.info())

# 3. Drop unneeded columns
columns_to_drop = ['EmployeeCount', 'Over18', 'StandardHours']
df.drop(columns=columns_to_drop, inplace=True, errors='ignore')

# 4. Convert Attrition to numeric (0/1)
df['Attrition_Numeric'] = df['Attrition'].apply(lambda x: 1 if x == 'Yes' else 0)

# 5. Create Age Group column
def classify_age(age):
    if age < 30:
        return '18-29 (Youth)'
    elif age <= 49:
        return '30-49 (Mid-Career)'
    else:
        return '50+ (Senior)'

df['Age_Group'] = df['Age'].apply(classify_age)

# 6. Trim whitespace in text columns (if any)
text_cols = df.select_dtypes(include=['object']).columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()



# 7. Save cleaned file 
df.to_csv("cleaned_hr_analytics.csv", index=False)
print("\n✅ Data cleaned successfully! File saved as: cleaned_hr_analytics.csv")