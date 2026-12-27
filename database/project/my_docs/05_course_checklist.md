# What we learned and where it is used

## Chapter 1

| Topic | Where |
|---|---|
| CREATE DATABASE, USE, SHOW, DESCRIBE | 01, 02 |
| INT, DECIMAL, FLOAT, CHAR, VARCHAR, TEXT, DATE, DATETIME | 01 |
| AUTO_INCREMENT | 01 |
| INSERT, SELECT, UPDATE, DELETE, DROP | 04, 05, app |
| Arithmetic + - * / % | 05, queries 16 to 20 |
| Comparison = <> > >= < <= | 05, 06, 07 |
| Primary, candidate, alternate, composite, foreign key | 01, `01_tables_and_relations.md` |
| Key, domain, referential integrity constraints | 01, tests |
| 1:1, 1:N, M:N with junction table | ERD |
| ERD and schema | `1_design/` |
| 1NF, 2NF, 3NF | `1_design/design_rationale.md` |

## Chapter 2

| Topic | Lab | Where |
|---|---|---|
| AND, OR, NOT, IN, BETWEEN, LIKE | 6 | 05, queries 6 to 14 |
| Aliases, concatenation | 6 | 05, 06 |
| INNER, LEFT, RIGHT JOIN | 7 | 05, queries 21 to 24 |
| SELF JOIN | course | 05, query 25 |
| FULL JOIN with UNION | course | 05, query 26 |
| UNION, UNION ALL | course, exam | 05, queries 27 and 28 |
| GROUP BY, HAVING, aggregates | 8 | 05, queries 29 to 33 |
| REPLACE INTO, 2 syntaxes | 9 | 05, queries 49 and 50, app (products of an inquiry) |
| NOT NULL, UNIQUE, CHECK, DEFAULT, FOREIGN KEY | 10 | 01 |
| ALTER: ADD, MODIFY, CHANGE, DROP, RENAME | 11 | 02 |
| Subqueries: single, multiple, correlated, nested | 12 | 05, queries 34 to 42 |
| ANY, ALL, EXISTS, NOT EXISTS | 12 | 05, queries 36 to 39 |
| Subquery in FROM, INSERT, UPDATE, DELETE | 12 | 05, queries 43 to 48 |
| Views: create, update, rename, drop | 13 | 07 |
| Functions: string, math, date, comparison, control flow | 14 | 06 |
| Procedures without and with parameters | 15 | 08 |

## Not in the course, but asked in the project PDF

| Topic | Where |
|---|---|
| Indexes | 03 |
| Transactions | 05 (queries 53 to 58), 08 |
| Triggers | 09 |
| Users, roles, GRANT, REVOKE | 10 |
| Backup and restore | 12, 13 |
| Password hashing, parameterized queries | app |

The professor can ask more questions about these, so read them twice.

## The project PDF, point by point

| Asked | Done |
|---|---|
| Users / Roles, Customers, Categories, Collections, Room Types, Products, Inventory, Showrooms, Inquiries, Audit Logs | 13 tables. Product Images is optional in the PDF, so we did not do it. Quote and visit requests are not separate types: the customer writes them in the message |
| ER diagram and relational schema in 3NF | `1_design/` |
| Schema, data, views, procedures, triggers, roles, backup scripts | `2_sql/` |
| CRUD on products, categories, collections, stock, customers, inquiries, showrooms, users | `3_app/` |
| Search and filters | Every list page |
| Validation in the database and in the interface | CHECK + messages |
| Design rationale and normalization | `1_design/design_rationale.md` |
| Presentation | `5_presentation/` |
| Test cases and results | `4_tests/` |
