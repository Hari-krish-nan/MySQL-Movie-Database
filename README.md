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

## Schema & Tables (7)
- Auth: `USER_AUTH`
- Entities: `Movies`, `Directors`, `Actors`, `Genres`
- Junctions: `Movie_Genres`, `Movie_Actors`
- Environment variables: `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` (defaults to `localhost`, `root`, empty, `project`).

## Known Limitations & Scope
- Coursework CRUD prototype; not hardened for production.
- `validate_login` checks credentials directly without password hashing or server-side session gating.
- Table-name casing is mixed across queries (`Movies`/`Movie_Genres` vs. `movies`/`movie_actors`), which can fail on case-sensitive filesystems.
- `search_movies` uses inner joins on genre/actor links, omitting records that lack either mapping.
- `demo.launch(share=True)` creates a public tunnel when run directly; set `share=False` for local-only runs.
