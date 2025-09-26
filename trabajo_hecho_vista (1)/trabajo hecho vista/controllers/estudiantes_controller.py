from flask import render_template, request, redirect, url_for
import models


def listar_estudiantes():
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT e.id, e.nombre, e.correo, c.nombre as curso FROM estudiantes e LEFT JOIN cursos c ON e.curso_id=c.id")
    estudiantes = cur.fetchall()
    con.close()
    return render_template('estudiantes.html', estudiantes=estudiantes)

def agregar_estudiante():
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM cursos")
    cursos = cur.fetchall()
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        curso_id = request.form['curso_id']
        cur.execute("INSERT INTO estudiantes (nombre, correo, curso_id) VALUES (%s, %s, %s)", (nombre, correo, curso_id if curso_id else None))
        con.commit()
        con.close()
        return redirect(url_for('listar_estudiantes'))
    con.close()
    return render_template('estudiante_form.html', estudiante=None, cursos=cursos)

def editar_estudiante(id):
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        curso_id = request.form['curso_id']
        cur.execute("UPDATE estudiantes SET nombre=%s, correo=%s, curso_id=%s WHERE id=%s", (nombre, correo, curso_id if curso_id else None, id))
        con.commit()
        con.close()
        return redirect(url_for('listar_estudiantes'))
    cur.execute("SELECT * FROM estudiantes WHERE id=%s", (id,))
    estudiante = cur.fetchone()
    cur.execute("SELECT * FROM cursos")
    cursos = cur.fetchall()
    con.close()
    return render_template('estudiante_form.html', estudiante=estudiante, cursos=cursos)

def eliminar_estudiante(id):
    con = models.conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM estudiantes WHERE id=%s", (id,))
    con.commit()
    con.close()
    return redirect(url_for('listar_estudiantes'))
