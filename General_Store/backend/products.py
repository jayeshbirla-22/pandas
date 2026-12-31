
def get_product_by_id(product_id):
    connection = None
    cursor = None

    try:
        # Database connection
        connection = get_connection()

        if connection is None:
             return None

        # Create cursor
        cursor = connection.cursor()

        # Fetch product by ID (SQL Injection safe)
        query = "SELECT * FROM Products WHERE product_id = %s;"
        cursor.execute(query, (product_id,))

        # Fetch one product
        row = cursor.fetchone()

        return row

    except Exception as error:
        print("Error fetching product:", error)
        return None

    finally:
        # Close cursor and connection
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Test function
if __name__ == "__main__":
    product = get_product_by_id(1)
    print(product)
