from flask import render_template, request, redirect, url_for
import models


def index():
    return render_template("index.html")

def listar_cursos():
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT c.id, c.nombre, c.descripcion, COUNT(e.id) as total_estudiantes FROM cursos c LEFT JOIN estudiantes e ON c.id=e.curso_id GROUP BY c.id")
    cursos = cur.fetchall()
    con.close()
    return render_template('cursos.html', cursos=cursos)

def agregar_curso():
    if request.method == 'POST':
        nombre = request.form['nombre']
        descripcion = request.form['descripcion']
        con = models.conectar()
        cur = con.cursor()
        cur.execute("INSERT INTO cursos (nombre, descripcion) VALUES (%s, %s)", (nombre, descripcion))
        con.commit()
        con.close()
        return redirect(url_for('listar_cursos'))
    return render_template('curso_form.html', curso=None)

def editar_curso(id):
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    if request.method == 'POST':
        nombre = request.form['nombre']
        descripcion = request.form['descripcion']
        cur.execute("UPDATE cursos SET nombre=%s, descripcion=%s WHERE id=%s", (nombre, descripcion, id))
        con.commit()
        con.close()
        return redirect(url_for('listar_cursos'))
    cur.execute("SELECT * FROM cursos WHERE id=%s", (id,))
    curso = cur.fetchone()
    con.close()
    return render_template('curso_form.html', curso=curso)

def eliminar_curso(id):
    con = models.conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM cursos WHERE id=%s", (id,))
    con.commit()
    con.close()
    return redirect(url_for('listar_cursos'))
