import pandas as pd
import mysql.connector

print("Connecting to MySQL...")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tojo@2026",   # change this
    database="retail_sales"
)

cursor = conn.cursor()

print("Loading CSV file...")

# Load CSV
df = pd.read_csv(r"C:/Users/mehul/OneDrive/Desktop/Projects/Data-Analyst-Projects/Project-1-Retail-Sales/data/superstore_mysql.csv")

print("Inserting data into MySQL...")

# Insert rows
for _, row in df.iterrows():
    sql = """
    INSERT INTO orders VALUES (
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s
    )
    """

    cursor.execute(sql, tuple(row))

conn.commit()

print("✅ Data inserted successfully!")

cursor.close()
conn.close()