# init_db.py
# -----------------------------------
# Database initialization script
# Creates tables and inserts sample data for portfolio application
# -----------------------------------

import sqlite3

# Database file name
DB_NAME = "portfolio.db"


def create_tables(conn):
    """
    Create all necessary tables if they do not exist:
    - skills
    - experience
    - education
    - projects
    """
    cur = conn.cursor()

    # Create 'skills' table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    # Create 'experience' table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS experience (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        company TEXT NOT NULL,
        period TEXT NOT NULL,
        description TEXT
    )
    """)

    # Create 'education' table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS education (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        degree TEXT NOT NULL,
        institution TEXT NOT NULL,
        year TEXT,
        details TEXT
    )
    """)

    # Create 'projects' table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        technologies TEXT,
        description TEXT
    )
    """)

    # Commit changes
    conn.commit()
    print("Tables created successfully.")


def insert_sample_data(conn):
    """
    Insert sample data into all tables.
    This data will be displayed in the web app for testing/demo purposes.
    """
    cur = conn.cursor()

    # Insert sample skills
    skills = [
        ("Python / APIs / AI",),
        ("HTML / CSS / JS / PHP",),
        ("SQL / PostgreSQL / SQL Server",),
        ("Excel / Power BI / Reporting",),
        ("Linux / VS Code",),
        ("Problem solving & app deployment",)
    ]
    cur.executemany("INSERT INTO skills (name) VALUES (?)", skills)

    # Insert sample experience
    experience = [
        ("IT / Developer", "Connect BPO", "2022‑Current",
         "Built internal apps, automated reporting, managed SQL databases, created Python scripts, improved operational efficiency."),
        ("Human Resource", "Connect BPO", "2021",
         "Site Reports, Hiring & Recruitment, Payroll Management, Attendance Control, Administration."),
        ("Administrator", "Las Américas Golden Tower", "2017‑2019",
         "Hiring, Payroll Management, Attendance Control."),
        ("Project Manager", "Tecnic Panamá S.A.", "2014",
         "Audits, Environmental Impact Analysis (GUPC).")
    ]
    cur.executemany(
        "INSERT INTO experience (title, company, period, description) VALUES (?,?,?,?)",
        experience
    )

    # Insert sample education
    education = [
        ("Business Administration", "Universidad Latina de Panamá", "2016", None),
        ("Microsoft Certification – Power BI", "Microsoft", "Current", None),
        ("Self-taught Full Stack Developer", "Personal Development", "Ongoing",
         "Data Analysis & Reporting | Hands-on experience building web apps, automating workflows, and managing SQL databases")
    ]
    cur.executemany(
        "INSERT INTO education (degree, institution, year, details) VALUES (?,?,?,?)",
        education
    )

    # Insert sample projects
    projects = [
        ("Mini Web App (You are in)", "HTML, CSS, JS", "Simple web app with responsive design."),
        ("Python Web App with SQL", "Python, SQLite, Flask", "Dynamic web app displaying profile data from database."),
        ("Data Reporting Tool", "Excel & Python", "Automated reporting tool combining Excel and Python scripts.")
    ]
    cur.executemany(
        "INSERT INTO projects (name, technologies, description) VALUES (?,?,?)",
        projects
    )

    # Commit changes
    conn.commit()
    print("Sample data inserted successfully.")


def main():
    """
    Main execution function:
    - Connects to the SQLite database
    - Creates tables
    - Inserts sample data
    - Closes connection
    """
    conn = sqlite3.connect(DB_NAME)
    print(f"Database '{DB_NAME}' connected.")

    create_tables(conn)
    insert_sample_data(conn)

    conn.close()
    print("Database setup complete.")


if __name__ == "__main__":
    main()
