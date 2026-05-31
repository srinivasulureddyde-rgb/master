from snowflakeconnection import get_connection

print("program started")

# Accept dynamic product_name input
product_name = input("Enter product name to search: ").strip()

if not product_name:
    print("Product name cannot be empty!")
else:
    conn = None
    cursor = None
    try:
        conn = get_connection()
        print("Connection established successfully!")
        cursor = conn.cursor()
        
        # Verify current database
        cursor.execute("SELECT CURRENT_DATABASE()")
        current_db = cursor.fetchone()
        if current_db:
            print(f"Current Database: {current_db[0]}")
        else:
            print("No database returned")
        
        # Execute parameterized query with product_name
        # Example: SELECT * FROM products WHERE product_name = ?
        # Adjust table name and column names as per your schema
        query = "SELECT * FROM products WHERE product_name = %s"
        cursor.execute(query, (product_name,))
        
        results = cursor.fetchall()
        if results:
            print(f"\nSearch results for '{product_name}':")
            # Print column names
            column_names = [desc[0] for desc in cursor.description]
            print("\t".join(column_names))
            # Print rows
            for row in results:
                print("\t".join(str(val) for val in row))
        else:
            print(f"No products found for '{product_name}'")
    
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
