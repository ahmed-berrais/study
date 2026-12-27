# Start here (for me)

## Read this first

1. `screens_guide.pdf`: every screen, how it is built, why, and what it is connected to. **Start here.**
2. `short_guide.pdf`: 5 pages to revise before the presentation.

The files below are only for more details.

## Details

1. `01_tables_and_relations.md`: the 14 tables, the links, why and how
2. `02_sql_scripts_explained.md`: tables, ALTER, indexes, data, views, procedures, triggers, roles, backup
3. `03_queries_explained.md`: every query, one by one
4. `04_python_connection.md`: how Python talks to MySQL
5. `05_course_checklist.md`: what we learned and where it is used
6. `06_professor_questions.md`: questions the professor can ask, with answers

`all_in_one.pdf` contains everything in one file.

## Run it on my computer

1. In `2_sql`, run the big command of the `README.md`. It asks for the MySQL root password once.
2. In `3_app`, create the venv, install, then `streamlit run app.py`.
3. Open http://localhost:8501

| Who | Login | Password |
|---|---|---|
| Admin | admin@showroom.tn | Admin123! |
| Staff | karim@showroom.tn | Staff123! |
| Customer | no login | - |

If something goes wrong:

| Message | Solution |
|---|---|
| MySQL is not running | `sudo systemctl start mysql` |
| The database refused the username or the password | Run `10_users_roles.sql` again |
| Table or view does not exist | Run all the scripts again from 01 |
| Access denied for root | `sudo mysql`, or use your root password |

## Demo for the professor (about 8 minutes)

1. **ERD**: show the 1:1, one 1:N, and the two junction tables.
2. **Terminal**: `USE showroom_meuble; SHOW TABLES; DESCRIBE products;`
3. **Bad data refused**: `INSERT INTO products (SKU, ProductName, Price, CategoryID, RoomTypeID) VALUES ('SOF-0001', 'Copy', 100, 1, 1);` gives error 1062.
4. **View**: `SELECT * FROM LowStockItems;`
5. **Procedure**: `CALL GetProductsInPriceRange(150, 600);`
6. **App, customer**: send a quote request without login.
7. **App, staff**: log in as Karim. The request is in Inquiries. Remove 100 units in Stock: refused.
8. **App, admin**: log in as Leila. Open Audit log: the trigger wrote who did what.
9. **Permission**: `mysql -u sm_customer -p` (password `Client#Meuble26`), then `SELECT * FROM showroom_meuble.customers;` gives error 1142.
10. **Tests**: open `4_tests/test_results.md`, 89 / 89.

After the demo, run the SQL scripts again to reset the data.
