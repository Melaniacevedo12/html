from flask import Flask, render_template

app = Flask(__name__)

def insert_data(nombre, email, telefono,edad, mendaje):
    conn= sqlite3.connect('database.db')
    cursor= conn.cursor()
    cursor.execute("INSERT INTO contactos (nombre, email, telefono, edad, mensaje) VALUES (?, ?, ?, ?, ?)", (nombre, email, telefono, edad, mendaje))
    conn.commit()
    conn.close()

@app.rpter('/contact', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        edad = request.form['edad']
        mensaje = request.form['mensaje']
        insert_data(nombre, email, telefono, edad, mensaje)
        return 'Formulario enviado con exito'
    return render_template('index.html')