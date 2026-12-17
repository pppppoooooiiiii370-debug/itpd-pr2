import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
cur.execute("INSERT INTO users (name) VALUES ('Алиса')")
cur.execute("INSERT INTO users (name) VALUES ('Боб')")
conn.commit()

def safe_search(username):
    cur.execute("SELECT name FROM users WHERE name = ?", (username,))
    return cur.fetchall()

def unsafe_search(username):
    query = "SELECT name FROM users WHERE name = '" + username + "'"
    try:
        cur.execute(query)
        return cur.fetchall()
    except Exception as e:
        return f"Ошибка: {e}"

print("=== Безопасный поиск ===")
print("Существующее имя:", safe_search("Алиса"))
print("Несуществующее имя:", safe_search("Неизвестный"))
print("Ввод с кавычкой:", safe_search("Алиса' OR '1'='1"))

print("\n=== Небезопасный поиск (демонстрация) ===")
print("Ввод с кавычкой:", unsafe_search("Алиса' OR '1'='1"))