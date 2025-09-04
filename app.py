import psycopg2

try:
    conn = psycopg2.connect(
        dbname="mydb",
        user="user",
        password="pass",
        host="db",   # 👈 change from "my-postgres" to "db"
        port="5432"
    )
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS test (id SERIAL PRIMARY KEY, name TEXT);")
    cur.execute("INSERT INTO test (name) VALUES ('Hello from Docker!') RETURNING id;")
    conn.commit()
    cur.execute("SELECT * FROM test;")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    cur.close()
    conn.close()
except Exception as e:
    print("Connection failed:", e)
