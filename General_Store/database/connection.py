
import mysql.connector # type: ignore

def get_connection(): # type: ignore
    try:
        connection = mysql.connector.connect( # type: ignore
            host="localhost",
            user="root",
            password="#Jayesh22",
            database="General_Store"
        )

        if connection.is_connected(): # type: ignore
            print("MySQL Database Connected Successfully!")

        return connection # type: ignore

    except mysql.connector.Error as error: # type: ignore
        print("Error connecting to MySQL:", error)# type: ignore
        return None


# Test database connection
if __name__ == "__main__":
    conn = get_connection()# type: ignore

    if conn:
        conn.close()# type: ignore
        print("Connection Closed!")
    else:
        print("Database Connection Failed!")
