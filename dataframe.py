import pandas as pd
from snowflakeconnection import get_connection

conn = None
cursor = None
try:
    conn = get_connection()
    print("Connection established successfully!")
    cursor = conn.cursor()
    # cursor.execute("use warehouse SRINIVAS_WH")
    # cursor.execute("ALTER WAREHOUSE MY_WH SET WAREHOUSE_STATE = 'STARTED'")

    product_name = input("Enter product name to search: ").strip()
    print("Warehouse started successfully!")
    query = "SELECT * FROM product WHERE product_name = %s"
    cursor.execute(query, (product_name,))
    df = pd.DataFrame(cursor.fetchall(), columns=[col[0] for col in cursor.description])
    print(df.head(10))
except Exception as e:
    print("Error occurred:", e)

finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()