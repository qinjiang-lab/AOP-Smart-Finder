# wos_to_json_safe.py

import pandas as pd
import json
import os
from ASF_paths import INPUT_FILE, INPUT_WORD, WORK_DIR

# ------------------------------
# Get input file from Main.py
# ------------------------------
input_word = INPUT_WORD

if not input_word:
    raise SystemExit("No INPUT_WORD received.")

if INPUT_FILE is None or not INPUT_FILE.is_file():
    raise FileNotFoundError("Input Excel file not found.")

input_file = INPUT_FILE

# DOI
columns_to_extract = ["Article Title", "Abstract", "UT (Unique ID)", "DOI"]

# ------------------------------
# Read Excel
# ------------------------------
try:
    df = pd.read_excel(input_file)
except FileNotFoundError:
    print(f"Error: File '{input_file}' not found. Please check the path.")
    exit()
except Exception as e:
    print(f"Error reading Excel file: {e}")
    exit()

# ------------------------------
# 兼容性处理：WOS有时候导出的列名叫 'DI'
# ------------------------------
if "DOI" not in df.columns and "DI" in df.columns:
    df = df.rename(columns={"DI": "DOI"})

if "UT (Unique ID)" not in df.columns:
    # 如果不在，再检查是否是 'UT (Unique WOS ID)'，如果是则改名
    if "UT (Unique WOS ID)" in df.columns:
        df = df.rename(columns={"UT (Unique WOS ID)": "UT (Unique ID)"})
# ------------------------------
# Check if required columns exist
# ------------------------------
for col in columns_to_extract:
    if col not in df.columns:
        print(f"Error: Column '{col}' not found in the Excel file. Please make sure you exported 'DOI' and 'Abstract' fields from WOS.")
        exit()

df_extract = df[columns_to_extract]
df_extract = df_extract.fillna("")
df_extract = df_extract.rename(columns={"UT (Unique ID)": "UT"})
data = df_extract.to_dict(orient="records")

# ------------------------------
# Output directory
# ------------------------------

WORK_DIR.mkdir(parents=True, exist_ok=True)

output_file = WORK_DIR / "wos_articles.json"

# ------------------------------
# Save as JSON
# ------------------------------
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully loaded {len(data)} articles.")
print()