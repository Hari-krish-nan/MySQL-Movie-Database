import os
import mysql.connector
from mysql.connector import Error

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "project")
    )

def validate_login(username, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Using parameterized queries to prevent SQL injection
    query = "SELECT * FROM USER_AUTH WHERE name = %s AND pass = %s"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None

def search_movies(search_query):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True) # Returns results as a dictionary
    
    sql = """
    SELECT 
        m.title, 
        d.director_name,
        GROUP_CONCAT(DISTINCT g.genre_name SEPARATOR ', ') AS genres,
        GROUP_CONCAT(DISTINCT a.actor_name SEPARATOR ', ') AS actors
    FROM Movies m
    JOIN Directors d ON m.director_id = d.director_id
    JOIN Movie_Genres mg ON m.movie_id = mg.movie_id
    JOIN Genres g ON mg.genre_id = g.genre_id
    JOIN Movie_Actors ma ON m.movie_id = ma.movie_id
    JOIN Actors a ON ma.actor_id = a.actor_id
    WHERE m.title LIKE %s OR a.actor_name LIKE %s
    GROUP BY m.movie_id;
    """
    
    param = f"%{search_query}%"
    cursor.execute(sql, (param, param))
    results = cursor.fetchall()
    conn.close()
    return results

def get_all_movies():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Display Data with GROUP BY and ORDER BY
    query = """
    SELECT 
        m.movie_id,
        m.title, 
        m.release_year,
        d.director_name,
        GROUP_CONCAT(DISTINCT g.genre_name SEPARATOR ', ') AS genres,
        GROUP_CONCAT(DISTINCT a.actor_name SEPARATOR ', ') AS actors
    FROM movies m
    JOIN directors d ON m.director_id = d.director_id
    LEFT JOIN movie_genres mg ON m.movie_id = mg.movie_id
    LEFT JOIN genres g ON mg.genre_id = g.genre_id
    LEFT JOIN movie_actors ma ON m.movie_id = ma.movie_id
    LEFT JOIN actors a ON ma.actor_id = a.actor_id
    GROUP BY m.movie_id, m.title, m.release_year, d.director_name
    ORDER BY m.title ASC;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

def get_all_movies_raw():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies ORDER BY movie_id ASC")
    res = cursor.fetchall()
    conn.close()
    return res

def get_all_directors():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM directors ORDER BY director_id ASC")
    res = cursor.fetchall()
    conn.close()
    return res

def get_all_actors():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM actors ORDER BY actor_id ASC")
    res = cursor.fetchall()
    conn.close()
    return res

def get_all_genres():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM genres ORDER BY genre_id ASC")
    res = cursor.fetchall()
    conn.close()
    return res

def get_movies_for_ui(search_query):
    # 1. Get the list of dictionaries from your existing function
    raw_results = search_movies(search_query)
    
    # 2. Convert to a list of lists (Gradio-friendly format)
    ui_data = []
    for movie in raw_results:
        row = [
            movie['title'],
            movie['director_name'],
            movie['genres'],
            movie['actors']
        ]
        ui_data.append(row)
        
    return ui_data

def insert_movie(m_id, title, year, duration, language, director_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Simple SQL insert
    query = "INSERT INTO Movies VALUES (%s, %s, %s, %s, %s, %s)"
    cursor.execute(query, (m_id, title, year, duration, language, director_id))
    
    conn.commit()
    conn.close()
    return f"Inserted {title}"

#For the Directors table
def insert_director(d_id, d_name, d_nat, d_birth): 
    conn = get_db_connection()
    cursor = conn.cursor()
    # The order must match your schema exactly
    query = "INSERT INTO directors VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (d_id, d_name, d_nat, d_birth))
    conn.commit()
    conn.close()
    return f"Inserted Director: {d_name}"

# For the Genres table
def insert_genre(g_id, g_name):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Genres VALUES (%s, %s)", (g_id, g_name))
    conn.commit()
    conn.close()
    return f"Inserted Genre: {g_name}"

# For the Actors table
def insert_actor(a_id, a_name, a_birth, a_nat):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO actors VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (a_id, a_name, a_birth, a_nat))
    conn.commit()
    conn.close()
    return f"Inserted Actor: {a_name}"

# Junction Table: Linking Movies to Genres
def link_movie_genre(m_id, g_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Movie_Genres VALUES (%s, %s)", (m_id, g_id))
    conn.commit()
    conn.close()
    return "Movie linked to Genre"

# Junction Table: Linking Movies to Actors
def link_movie_actor(m_id, a_id, role_name):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO movie_actors VALUES (%s, %s, %s)"
    cursor.execute(query, (m_id, a_id, role_name))
    conn.commit()
    conn.close()
    return f"Movie linked to Actor as {role_name}"

def delete(table_choice, record_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        if table_choice == "Movies":
            # Clear junction links first
            cursor.execute("DELETE FROM movie_genres WHERE movie_id = %s", (record_id,))
            cursor.execute("DELETE FROM movie_actors WHERE movie_id = %s", (record_id,))
            # Delete the movie
            cursor.execute("DELETE FROM movies WHERE movie_id = %s", (record_id,))
            
        elif table_choice == "Actors":
            # Clear junction links first
            cursor.execute("DELETE FROM movie_actors WHERE actor_id = %s", (record_id,))
            # Delete the actor
            cursor.execute("DELETE FROM actors WHERE actor_id = %s", (record_id,))
            
        elif table_choice == "Genres":
            # Clear junction links first
            cursor.execute("DELETE FROM movie_genres WHERE genre_id = %s", (record_id,))
            # Delete the genre
            cursor.execute("DELETE FROM genres WHERE genre_id = %s", (record_id,))
            
        elif table_choice == "Directors":
            # If movies exist for this director, it will trigger the ForeignKey exception below.
            cursor.execute("DELETE FROM directors WHERE director_id = %s", (record_id,))
            
        else:
            return "Please select a valid table."

        conn.commit()
        
        # Check if anything was actually deleted
        if cursor.rowcount == 0:
            return f"No record found with ID: {record_id} in the {table_choice} table."
            
        return f"Successfully deleted ID {record_id} from {table_choice}."
        
    except Error as e:
        conn.rollback()
        # Error 1451 is the specific MySQL code for a Foreign Key constraint failure
        if e.errno == 1451:
            return "❌ Cannot delete: This record is still linked to other data (e.g., this Director still has Movies in the database)."
        return f"Database Error: {e}"
    finally:
        conn.close()

def update_movie(cond_col_ui, cond_val, update_col_ui, new_val):
    # Safely map the Dropdown text to actual database column names
    col_map = {
        "Movie ID": "movie_id",
        "Title": "title",
        "Release Year": "release_year",
        "Duration": "duration",
        "Language": "language"
    }
    
    # Validation catch
    if cond_col_ui not in col_map or update_col_ui not in col_map:
        return "Please select valid columns from the dropdowns."
        
    db_cond_col = col_map[cond_col_ui]
    db_update_col = col_map[update_col_ui]

    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # The column names are injected via f-string (safe because they are mapped)
        # The actual user values are parameterized (%s) to prevent SQL injection
        query = f"UPDATE movies SET {db_update_col} = %s WHERE {db_cond_col} = %s"
        cursor.execute(query, (new_val, cond_val))
        
        conn.commit()
        
        if cursor.rowcount == 0:
            return f"No records found where {cond_col_ui} = '{cond_val}'"
        return f"Successfully updated {cursor.rowcount} row(s)."
    except Error as e:
        conn.rollback()
        return f"Database Error: {e}"
    finally:
        conn.close()

