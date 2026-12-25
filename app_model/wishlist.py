"""
wishlist.py - each user's travel wishlist, saved in the database.
"""


class Wishlist:
    def __init__(self, conn, username):
        self.conn = conn
        self.username = username
        conn.execute("""CREATE TABLE IF NOT EXISTS wishlist (
                            username TEXT, country TEXT, visited INTEGER DEFAULT 0,
                            UNIQUE (username, country))""")

    def add(self, country):
        self.conn.execute("INSERT OR IGNORE INTO wishlist (username, country) VALUES (?, ?)",
                          (self.username, country))
        self.conn.commit()

    def get_all(self):
        cur = self.conn.execute("SELECT country, visited FROM wishlist WHERE username = ?",
                                (self.username,))
        return cur.fetchall()

    def mark_visited(self, country):
        self.conn.execute("UPDATE wishlist SET visited = 1 WHERE username = ? AND country = ?",
                          (self.username, country))
        self.conn.commit()

    def remove(self, country):
        self.conn.execute("DELETE FROM wishlist WHERE username = ? AND country = ?",
                          (self.username, country))
        self.conn.commit()