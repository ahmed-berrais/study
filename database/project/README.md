# Showroom Meuble DBMS

Database project: furniture showroom management with MySQL 8 and Streamlit.

| Deliverable | Location |
|---|---|
| ER diagram, relational schema, design rationale | `1_design/` |
| SQL scripts | `2_sql/` |
| Interface | `3_app/` |
| Test cases and results | `4_tests/` |
| Presentation | `5_presentation/` |

## Install the database

From the `2_sql` folder, run the scripts in order:

```bash
cat 01_create_tables.sql 02_alter_tables.sql 03_indexes.sql 04_insert_data.sql 05_queries.sql 06_functions.sql 07_views.sql 08_procedures.sql 09_triggers.sql 10_users_roles.sql 11_reports.sql | mysql -u root -p -t
```

`01_create_tables.sql` drops the old `showroom_meuble` database first. Run it again to go back to the original data.

## Start the interface

```bash
cd ../3_app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

| Login | Password | Role |
|---|---|---|
| admin@showroom.tn | Admin123! | Admin |
| karim@showroom.tn | Staff123! | Staff |

All names, emails, phone numbers and passwords are sample data for a local demonstration.

## Backup and restore

```bash
./12_backup.sh
./13_restore.sh backups/file.sql
```

## Tests

```bash
python 4_tests/tests.py
```

The results are saved in `4_tests/test_results.md`.
