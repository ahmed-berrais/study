import hashlib
import hmac
import os

from db import run_select

ITERATIONS = 200000


def hash_password(password):
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return salt.hex() + "$" + digest.hex()


def check_password(password, stored):
    salt, digest = stored.split("$")
    result = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), ITERATIONS)
    return hmac.compare_digest(result.hex(), digest)


def login(email, password):
    rows = run_select(
        "login",
        """SELECT u.UserID, u.FullName, u.PasswordHash, u.ShowroomID, r.RoleName
        FROM users AS u INNER JOIN roles AS r ON u.RoleID = r.RoleID
        WHERE u.Email = %s AND u.IsActive = 1""",
        (email,),
    )
    if rows and check_password(password, rows[0]["PasswordHash"]):
        user = rows[0]
        del user["PasswordHash"]
        return user
    return None
