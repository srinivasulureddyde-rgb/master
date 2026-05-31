from snowflakeconnection import get_connection

print("program started")

conn = None
cursor = None
try:
    conn = get_connection()
    print("Connection established successfully!")
    cursor = conn.cursor()
    cursor.execute("SELECT current_user()")
    current_user = cursor.fetchone()
    if current_user:
        print(f"Current User: {current_user[0]}")
    else:
        print("No user returned")
except Exception as e:
    print("Unable to connect or query:", e)
finally:
    if cursor is not None:
        try:
            cursor.close()
        except Exception:
            pass
    if conn is not None:
        try:
            conn.close()
        except Exception:
            pass

print("Finished.")
