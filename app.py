from flask import Flask, request, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

db = get_db()
cursor = db.cursor()

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
""")
cursor.executemany(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    [("admin", "1234"), ("luiz", "123"), ("aluno", "teste")]
)
db.commit()


@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    print('Username:', username)
    print('Password:', password)

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"


    # SELECT * FROM users WHERE username = '' AND password = ''' OR '1'='1; drop table users; --'
    cursor = db.cursor()
    cursor.execute(query)
    user = cursor.fetchone()

    if user:
        return redirect(url_for("dashboard", user=user[1], q=query))
    else:
        return f"<h2>Login falhou!</h2><p><b>Query executada:</b> {query}</p>"

@app.route("/dashboard")
def dashboard():
    user = request.args.get("user")
    q = request.args.get("q")
    return render_template("dashboard.html", user=user, query=q)

if __name__ == "__main__":
    app.run(debug=True)