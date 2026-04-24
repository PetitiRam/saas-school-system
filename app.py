from flask import Flask, request, session, redirect
import sqlite3

app = Flask(__name__)
app.secret_key = "saas_secret"

# ---------------- DB ----------------
def db():
    return sqlite3.connect("saas.db")
                                                                          
# ---------------- HOME ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"

@app.route("/admin", methods=["GET","POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USER and password == ADMIN_PASS:
            session["admin"] = True
            return redirect("/admin/dashboard")

        return "Wrong admin credentials"

    return """
    <h2>Admin Login</h2>
    <form method="POST">
        <input name="username" placeholder="Admin Username"><br><br>
        <input name="password" type="password" placeholder="Password"><br><br>
        <button>Login</button>
    </form>
    """
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/")
def home():
    return """
    <h1>SaaS School System</h1>
    <a href='/register'>Register School</a><br>
    <a href='/login'>School Login</a><br>
    <a href='/admin'>Admin Panel</a>
    """
                                            
# ---------------- REGISTER ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = db()
c = conn.cursor()

# 🏫 SCHOOLS (SAAS CORE)
c.execute("""
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (will later link to school_id)
c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
                            
        return "School Registered"

    return """
    <h2>Register School</h2>
    <form method='POST'>
    <input name='name' placeholder='School Name'><br><br>
    <input name='email' placeholder='Email'><br><br>
    <input name='password' type='password' placeholder='Password'><br><br>
    <button>Register</button>
    </form>
    """
                                         
# ---------------- LOGIN ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = db()
c = conn.cursor()
@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin"):
        return redirect("/admin")

    conn = db()
    c = conn.cursor()
    c.execute(conn = db()
c = conn.cursor()

# 🏫 SCHOOLS
c.execute("""
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
                  
    html = "<h1>ADMIN CONTROL PANEL</h1>"
    html += "<a href='/logout'>Logout</a><hr>"

    for s in schools:
        html += f"""
        <div style='border:1px solid black;padding:10px;margin:10px'>
            <p><b>ID:</b> {s[0]}</p>
            <p><b>Name:</b> {s[1]}</p>
            <p><b>Email:</b> {s[2]}</p>
            <p><b>Status:</b> {s[4]}</p>
            <p><b>Plan:</b> {s[5]}</p>

            <a href='/block/{s[0]}'>Block</a> |
            <a href='/unblock/{s[0]}'>Unblock</a> |     
            <a href='/delete/{s[0]}'>Delete</a>
        </div>
        """                                                                               
@app.route("/block/<int:id>")
def block_school(id):
    conn = db()
    c = conn.cursor()
    c.exconn = db()
c = conn.cursor()

# 🏫 SCHOOLS
c.execute("""
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")
                        
conn.commit()
conn.close()
    conn.commit()
    conn.close()
    return redirect("/admin/dashboard")
    return html
@app.route("/unblock/<int:id>")
def unblock_school(id):
    conn = db()                                             
    c = conn.cursor()
    c.execute("conn = db()
c = conn.cursor()

# 🏫 SCHOOLS
c.execute("""
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
    return redirect("/admin/dashboard")
@app.route("/delete/<int:id>")
def delete_school(id):
    conn = db()
    c = conn.cursor()
    c.execute("DELETE FROM schools WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/admin/dashboard")
# 🏫 SCHOOLS (SAAS CORE).execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
      (   """ (session["school_id"], name, class_name))
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
      
               
# 📝 MARKS
c.execute("""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
                    
        if school:
            if school[4] == "blocked":
                return "This school is blocked"

            session["school"] = school[1]
            return redirect("/dashboard")

        return "Invalid login"

    return """
    <h2>School Login</h2>
    <form method='POST'>
    <input name='email' placeholder='Email'><br><br>
    <input name='password' type='password'><br><br>
    <button>Login</button>
    </form>
    """
                                             
# ---------------- DASHBOARD ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/dashboard")
def dashboard():
    if "school" not in session:
        return redirect("/login")

    return f"""
    <h1>Welcome {session['school']}</h1>
    <a href='/logout'>Logout</a>
    """
                                               
# ---------------- ADMIN PANEL ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/admin")
def admin():
    conn = db()
c = conn.cursor()

# 🏫 SCHOOLS (SAAS CORE)
c.execute("""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (will later link to school_id)
c.excuteconn = db()
c = conn.cursor()

# 🏫 SCHOOLS
c.execute("""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (NOW LINKED TO SCHOOL)
c.execute("""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS (NOW LINKED TO SCHOOL)
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()


                
    html = "<h1>ADMIN PANEL</h1>"

    for s in data:
        html += f"""
        <div style='border:1px solid black;padding:10px;margin:10px'>
        <p>ID: {s[0]}</p>
        <p>Name: {s[1]}</p>
        <p>Email: {s[2]}</p>
        <p>Status: {s[4]}</p>

        <a href='/block/{s[0]}'>Block</a> |
        <a href='/delete/{s[0]}'>Delete</a>
        </div>
        """

    return html
                                                 
# ---------------- BLOCK SCHOOL ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/block/<int:id>")
def block(id):
    conn = db()
c = conn.cursor()

# 🏫 SCHOOLS (SAAS CORE)
c.execute("""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))
conn = db()
c = conn.cursor()

# 🏫 SCHOOLS
c.execute("""
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (NOW LINKED TO SCHOOL)
c.execute("""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS (NOW LINKED TO SCHOOL)
c.execute(""c.execute("INSERT INTO students (school_id, name, class) VALUES (?, ?, ?)",
          (session["school_id"], name, class_name))"
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    school_id INTEGER,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
# 👨‍🎓 STUDENTS (will later link to school_id)
c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
    return redirect("/admin")
                                                             
# --/-------------- DELETE SCHOOL ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/delete/<int:id>")
def delete(id):
    conn = db()
c = conn.cursor()

# 🏫 SCHOOLS (SAAS CORE)
c.execute("""
CREATE TABLE IF NOT EXISTS schools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    status TEXT DEFAULT 'active',
    plan TEXT DEFAULT 'free'
)
""")

# 👨‍🎓 STUDENTS (will later link to school_id)
c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    class TEXT
)
""")

# 📝 MARKS
c.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student TEXT,
    subject TEXT,
    score TEXT
)
""")

conn.commit()
conn.close()
    return redirect("/admin")
                                          
# ---------------- LOGOUT ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "1234"
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)def is_paid_school():
    conn = db()
    c = conn.cursor()

    c.execute("SELECT plan FROM schools WHERE id=?", (session["school_id"],))
    plan = c.fetchone()[0]

    conn.close()

    return plan == "pro"
