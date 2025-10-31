# app.py
# -----------------------------------
# Flask application for Portfolio Web App
# Provides routes to render the homepage and fetch profile data from SQLite database
# -----------------------------------

from flask import Flask, render_template, jsonify
import sqlite3

# Initialize Flask app
app = Flask(__name__)

# Path to SQLite database
DB_PATH = 'portfolio.db'


def get_db_data(category):
    """
    Fetch data from the database based on the selected category.

    Args:
        category (str): The category to fetch ('skills', 'experience', 'education', 'projects')

    Returns:
        list: A list of data items (strings for skills, dictionaries for other categories)
    """
    # Connect to SQLite database
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Query the database based on category
    if category == "skills":
        cur.execute("SELECT name FROM skills")
        # Return a simple list of skill names
        data = [row[0] for row in cur.fetchall()]

    elif category == "experience":
        cur.execute("SELECT title, description FROM experience")
        # Return a list of dictionaries with title and description
        data = [{"title": row[0], "description": row[1]} for row in cur.fetchall()]

    elif category == "education":
        cur.execute("SELECT degree, details FROM education")
        # Return a list of dictionaries with degree and details
        data = [{"degree": row[0], "details": row[1]} for row in cur.fetchall()]

    elif category == "projects":
        cur.execute("SELECT name, tech FROM projects")
        # Return a list of dictionaries with project name and technologies
        data = [{"name": row[0], "tech": row[1]} for row in cur.fetchall()]

    else:
        # If category is not recognized, return empty list
        data = []

    # Close database connection
    conn.close()
    return data


# -----------------------------------
# Routes
# -----------------------------------

@app.route("/")
def home():
    """
    Render the homepage of the portfolio web application.
    """
    return render_template("index.html")


@app.route("/get_data/<category>")
def get_data(category):
    """
    API route to fetch data for a given category in JSON format.

    Args:
        category (str): The category to fetch data for

    Returns:
        JSON: Data for the requested category
    """
    data = get_db_data(category)
    return jsonify(data)


# -----------------------------------
# Main entry point
# -----------------------------------
if __name__ == "__main__":
    # Run the Flask app in debug mode for development
    app.run(debug=True)
