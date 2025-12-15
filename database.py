import sqlite3
from flask import Flask, request, jsonify
import os
DB_Name =os.getenv("TEST_DB" , "recipes.db")
app = Flask(__name__)

def get_connection():
    conn = sqlite3.connect(DB_Name)
    return conn
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS recipes(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    ingredients TEXT NOT NULL,
                    instructions TEXT NOT NULL
                )
                """)
    conn.commit()
    conn.close()
def add_a_recipe(name, ingredients, instructions):
    conn = get_connection()
    cursor = conn.cursor()
    if not (isinstance(name , str) and isinstance(ingredients , str) and isinstance(instructions , str)):
        raise ValueError("The input type is wrong")
    cursor.execute("""
                   INSERT INTO recipes (name, ingredients, instructions)
                   VALUES (?,?,?)
                   """,(name , ingredients, instructions))
    conn.commit()
    conn.close()
    return f"message: {name} was added to database successfully"
def delete_a_recipe(recipe_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    before = len(cursor.execute("""
                   SELECT * FROM recipes
                   """).fetchall())
    cursor.execute("""
                   DELETE FROM recipes WHERE id = ?
                   """,(int(recipe_id),))
    
    conn.commit()
    after = len(cursor.execute("""
                   SELECT * FROM recipes
                   """).fetchall())
    
    conn.close()
    if before == after:
        return f"error no id {recipe_id} was found in database to delete"
    return f"message id {recipe_id} was deleted successfully!"
def all_recipes():
    conn = get_connection()
    cursor = conn.cursor()
    list_all = []
    result = cursor.execute("""
                            SELECT * FROM recipes
                            """).fetchall()
    
    if result == []:
        conn.commit()
        conn.close()
        return f"Error : There are no recipes in database"
    for i in result:
        list_all.append({
            "id" : i[0],
            "name" : i[1],
            "ingredients" : i[2],
            "instructions" : i[3] 
        })
    
    conn.commit()
    conn.close()
    return list_all
def get_single_id(recipe_id):
    conn = get_connection()
    cursor = conn.cursor() 
    result = cursor.execute("""
                   SELECT * FROM recipes WHERE id = ?
                   """,(recipe_id,)).fetchone()
    if result:
        return {
            "id" : result[0],
            "name" : result[1],
            "ingredients" : result[2],
            "instructions" : result[3] 
        }
    return f"error : There is no id {recipe_id} in database."

# Add this function to database.py
def close_all_connections():
    """Close all SQLite connections to allow file deletion"""
    import gc
    gc.collect()  # Force garbage collection to close connections    
