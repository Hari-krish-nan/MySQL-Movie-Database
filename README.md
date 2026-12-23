# 7-Table MySQL Movie Database & Gradio UI

A relational movie database application backed by MySQL and paired with a Python/Gradio web interface for full CRUD workflows.

## Features
- Normalized 7-table relational schema in MySQL
- Gradio UI supporting search, insertion, display, update, and deletion operations
- Separation between database connection/query logic and interface handlers

## Setup & Usage
1. Provision MySQL and execute the schema/setup scripts included in the repository.
2. Configure your local database connection details (keep credentials out of version control).
3. Install Python dependencies (`mysql-connector-python` or equivalent, `gradio`) and launch the app script.

## Data & Seed Files
- The included CSV files (`Movies.csv`, `Actors.csv`, `Genres.csv`, `Directors.csv`, `Movie_Actors.csv`, `Movie_Genres.csv`) are synthetic/AI-generated placeholder data created solely to exercise foreign keys, joins, and CRUD operations—not real-world or scraped records.

## Coursework Appendage: 7-Table MySQL Movie Database

* **Context:** Database Management Systems (DBMS) project built in a **3-person team** as part of B.Tech Computer Science coursework at Federal Institute of Science and Technology (FISAT), focused on relational modeling and application integration.
* **Scope & Implementation:** Designed and implemented a normalized 7-table schema in MySQL paired with a Gradio interface supporting Create, Read, Update, and Delete (CRUD) operations.
* **Key Takeaways:** Collaborated across a 3-member team on relational schema normalization, foreign-key integrity, SQL query execution, and connecting database operations to an interactive web UI.
