print("🚀 Script is running...")

import pandas as pd
import sqlite3

try:
    # Load data
    df = pd.read_csv('../data/sales.csv', encoding='latin1')
    print("✅ Data loaded")

    # Clean
    df = df.dropna()
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    df = df.dropna(subset=['Order Date'])
    df['YearMonth'] = df['Order Date'].dt.to_period('M').astype(str)

    print("✅ Cleaning done")

    # Analysis
    print("💰 Total Sales:", df['Sales'].sum())

    # ---------------- DATABASE ----------------
    print("👉 ENTERING DATABASE STEP")

    conn = sqlite3.connect('../database/sales.db')
    df.to_sql('sales_data', conn, if_exists='replace', index=False)
    conn.close()

    print("✅ Database saved")

except Exception as e:
    print("❌ ERROR:", e)