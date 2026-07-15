from database.db import get_connection

def execute_query(query, values=None, fetch_one=False, fetch_all=False ,return_id=False):

    conn = get_connection() 
    if conn is None:
        raise RuntimeError("Database connection failed — check DB credentials, host, and whether MySQL is running locally.")
    cursor = conn.cursor(dictionary=True)  #A cursor is used to execute SQL queries.

    cursor.execute(query, values or ()) #query = "SELECT * FROM users WHERE id = %s"
                                        #values = (1,)

    if fetch_one:
        result = cursor.fetchone()  # Fetch a single row
    
    elif fetch_all:
        result = cursor.fetchall() # Fetch all rows

    elif return_id:
        result = cursor.lastrowid  # Return the last inserted ID

    else:
        result = None

    conn.commit()
    cursor.close()
    conn.close()

    return result