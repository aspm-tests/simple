import sqlite3


def get_user(requester_username, username):
    """Return the authenticated user's own non-sensitive profile fields."""
    if requester_username != username:
        raise PermissionError("cannot access another user's record")

    with sqlite3.connect("users.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT username FROM users WHERE username = ?",
            (username,),
        )
        return cursor.fetchall()


def login(user, password):
    """SQL injection via string formatting — Bandit B608."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user='%s' AND pass='%s'" % (user, password))
    return cursor.fetchone()
