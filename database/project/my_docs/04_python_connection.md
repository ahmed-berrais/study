# How Python is connected to MySQL

## Why not psycopg2?

psycopg2 speaks only with **PostgreSQL**. We tried it on MySQL and the connection is refused. For MySQL we use **mysql-connector-python**, which is the first example in the project PDF. The two libraries follow the same standard (DB-API), so the steps have the same names:

| Step | mysql-connector-python | psycopg2 |
|---|---|---|
| Connect | `mysql.connector.connect(...)` | `psycopg2.connect(...)` |
| Cursor | `conn.cursor()` | `conn.cursor()` |
| Execute | `cursor.execute(sql, params)` | same |
| Parameters | `%s` | `%s` |
| Read | `cursor.fetchall()` | same |
| Save | `conn.commit()` | same |
| Cancel | `conn.rollback()` | same |
| Close | `cursor.close()`, `conn.close()` | same |

## The way of a click

1. The user clicks a button in a page of `screens/`.
2. The page calls a function of `ui.py`, which knows who is connected and which account to use.
3. `ui.py` calls `db.py`.
4. `db.py` opens the connection, sends the SQL, saves, closes.
5. MySQL checks the permissions, the constraints and the triggers.
6. The page shows the result or a clear message.

| File | Job |
|---|---|
| config.py | Host, port, database name, the 4 accounts |
| db.py | The **only** file that opens a connection |
| auth.py | Passwords and login |
| ui.py | Functions shared by the pages (table, messages, lists) |
| app.py | The menu, different for customer, staff and admin |
| screens/ | One file per page |

## db.py, function by function

### get_connection: the wire

```python
def get_connection(account):
    conn = mysql.connector.connect(
        host=HOST,
        port=PORT,
        database=DATABASE,
        user=ACCOUNTS[account]["user"],
        password=ACCOUNTS[account]["password"],
    )
    return conn
```

`account` is login, customer, staff or admin. With it we take the username and the password in config.py. `conn` is the open line between Python and MySQL.

### run_select: to read

```python
def run_select(account, query, params=()):
    conn = get_connection(account)
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()
```

1. Open the connection.
2. `cursor` = the tool that sends the SQL and receives the rows. `dictionary=True`: each row is a dictionary, so we write `row["Price"]` and not `row[4]`.
3. `execute(query, params)` sends the query and the values.
4. `fetchall()` takes all the rows.
5. `finally` runs always, also after an error: we close the cursor and the connection.

No commit: a SELECT changes nothing.

### run_write: INSERT, UPDATE, DELETE

```python
def run_write(account, query, params=(), user_id=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute("SET @app_user_id = %s", (user_id,))
        cursor.execute(query, params)
        conn.commit()
        return cursor.rowcount
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()
```

- `SET @app_user_id`: gives the ID of the employee to the triggers. It must be the same connection, because this variable lives only in the session.
- `commit()`: saves. **Without commit, the change is lost**, because the connector starts with autocommit off.
- `except Error`: something is refused, so `rollback()` cancels, and `raise` sends the error to the page.

### run_transaction: several queries together

```python
def run_transaction(account, steps, user_id=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute("SET @app_user_id = %s", (user_id,))
        for query, params in steps:
            cursor.execute(query, params)
        conn.commit()
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()
```

To edit a product we change products and product_specifications. One commit at the end: the two are saved or none.

### run_procedure: CALL

```python
def run_procedure(account, name, params=(), user_id=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute("SET @app_user_id = %s", (user_id,))
        cursor.callproc(name, params)
        rows = []
        for result in cursor.stored_results():
            columns = result.column_names
            for row in result.fetchall():
                rows.append(dict(zip(columns, row)))
        conn.commit()
        return rows
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()
```

`callproc("UpdateStock", (1, 2, 5))` is the same as `CALL UpdateStock(1, 2, 5)`. A procedure can give several results, so we read `stored_results()`. `zip` puts each column name with its value.

### error_message: clear messages

MySQL gives a number (`error.errno`). We change it to a simple sentence:

| Number | Meaning |
|---|---|
| 1048 | NOT NULL |
| 1062 | UNIQUE or PRIMARY KEY duplicate |
| 1142, 1370 | No permission |
| 1451 | We cannot delete the parent |
| 1452 | The parent does not exist |
| 3819 | CHECK refused |
| 1644 | Our SIGNAL in a procedure or a trigger |

## %s and SQL injection

Bad:

```python
cursor.execute("SELECT * FROM users WHERE Email = '" + email + "'")
```

If someone writes `' OR '1'='1`, the text becomes part of the SQL and this person gets all the users.

Good, and what we do everywhere:

```python
cursor.execute("SELECT * FROM users WHERE Email = %s", (email,))
```

The connector protects the value, so it stays a simple text. `(email,)` has a comma because it must be a tuple. For LIKE, the `%` go in the value: `f"%{search}%"`.

In the lists, we add pieces like `" AND c.City = %s"` to the query. It is safe: the pieces are written by us, only the values come from the user.

## The passwords

```python
def hash_password(password):
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return salt.hex() + "$" + digest.hex()


def check_password(password, stored):
    salt, digest = stored.split("$")
    result = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), ITERATIONS)
    return hmac.compare_digest(result.hex(), digest)
```

- **Hash**: a calculation in one direction. From the hash, we cannot go back to the password.
- **Salt**: random bytes added before the calculation. Two people with the same password have two different hashes.
- **200000**: the calculation is repeated, so trying millions of passwords is very slow.
- In the table: `salt$hash`.
- At the login, we calculate again with the same salt and compare. `compare_digest` compares in a safe way.

## Streamlit in 2 minutes

- Streamlit runs the page **from the top to the bottom at each click**.
- `st.session_state` keeps values between two runs: the connected user, the message.
- `st.form`: the page waits for the button before running.
- `st.rerun()`: runs again to show the new data.
- `form_key` changes the name of the form after each save. A new name = an empty form, and the box "I confirm the deletion" is empty again.
- The menu in `app.py` shows only the pages of the role. But the real protection is in MySQL: the staff account cannot read users, even if someone finds the page.

## Example from the beginning to the end: remove 100 units

1. Karim (Staff) chooses the product, the showroom, -100, and clicks.
2. `run_procedure("staff", "UpdateStock", (10, 5, -100), 2)`
3. Connection with sm_staff, `SET @app_user_id = 2`, then CALL.
4. The procedure sees that the stock would go below 0: SIGNAL.
5. The handler does ROLLBACK and sends the error 1644.
6. Python catches it, `error_message` gives "Not enough stock for this operation", and the page shows it in red.
