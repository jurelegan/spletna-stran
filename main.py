from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template("main.html")

@app.route('/test/<username>')
def test(username):
   return render_template("test.html", username=username)

@app.route('/form/')
def janez():
    return render_template("form.html")

def preveri_uporabnika(name, geslo):
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM uporabniki WHERE ime = ? AND geslo = ?", (name, geslo))
    uporabnik = cursor.fetchone()
    conn.close()
    return uporabnik is not None

@app.route('/odaja/')
def odaja():
    name = request.args.get("name")
    geslo = request.args.get("geslo")
    print(name, geslo)
    if preveri_uporabnika(name, geslo):
        return "Hvala za prijavo " + name
    else:
        return render_template("form.html", infotext="Ni uspelo – napačni podatki.")


@app.route('/view_db/')
def view_db():
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    cursor.execute("select  * from contacts")
    return cursor.fetchall() 

@app.route('/registracija/')
def registracja():
    return render_template("registracija.html")
    
@app.route('/registracija-submit')
def form_submit():
    uporabnisko_ime = request.args.get("name")
    geslo = request.args.get("geslo")
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    insert_command = 'INSERT INTO contacts(first_name, last_name)\
        VALUES ("'+uporabnisko_ime+'", "'+geslo+'")'
    print(insert_command)
    cursor.execute(insert_command)
    conn.commit()
    return "V izdelavi"  
        



   
app.run(debug=True)
