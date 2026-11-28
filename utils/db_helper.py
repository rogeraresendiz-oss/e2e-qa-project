import mysql.connector
from utils.config import DB_CONFIG


class DBHelper:
    """Direct DB access used by tests to verify and clean data."""

    def __init__(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)

    def get_user(self, username):
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE username=%s", (username,))
        row = cur.fetchone()
        cur.close()
        self.conn.commit()  # end the read snapshot so later reads see fresh data
        return row

    def delete_user(self, username):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM users WHERE username=%s", (username,))
        self.conn.commit()
        cur.close()

    def close(self):
        self.conn.close()
