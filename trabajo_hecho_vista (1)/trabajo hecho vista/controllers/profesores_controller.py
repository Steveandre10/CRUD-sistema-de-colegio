from flask import render_template, request, url_for, redirect
import models



def listar_profesores():
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT profesores.id_profesor, profesores.nombre_profesor, profesores.correo_profesor, cursos.nombre AS curso  FROM profesores LEFT JOIN cursos ON profesores.curso_id=cursos.id")
    profesores = cur.fetchall()
    con.close()
    return render_template('profesores.html', profesores=profesores)

def agregar_profesor():
    con = models.conectar()
    cur= con.cursor(dictionary=True)
    if request.method=='POST':
        nombre_profesor = request.form['nombre_profesor']
        correo_profesor = request.form['correo_profesor']
        curso_profesor = request.form['curso_id']
        cur.execute("INSERT INTO profesores (nombre_profesor, correo_profesor, curso_id) VALUES (%s, %s, %s)", (nombre_profesor, correo_profesor, curso_profesor))
        con.commit()
        cur.close()
        con.close()
        return redirect(url_for('listar_profesores'))
    
    cur.execute("SELECT * FROM cursos")
    cursos = cur.fetchall()
    cur.close()
    con.close()

    return render_template('profesor_form.html', profesor = None, cursos=cursos)

def editar_profesor(id):
    con = models.conectar()
    cur = con.cursor(dictionary=True)
    if request.method == 'POST':
        nombre_profesor = request.form['nombre_profesor']
        correo_profesor = request.form['correo_profesor']
        curso_id = request.form['curso_id']
        cur.execute("UPDATE profesores SET nombre_profesor=%s, correo_profesor=%s, curso_id=%s WHERE id_profesor=%s", (nombre_profesor, correo_profesor, curso_id if curso_id else None, id))
        con.commit()
        con.close()
        return redirect(url_for('listar_profesores'))
    cur.execute("SELECT * FROM profesores WHERE id_profesor=%s", (id,))
    profesor = cur.fetchone()
    cur.execute("SELECT * FROM cursos")
    cursos = cur.fetchall()
    con.close()
    return render_template('profesor_form.html', profesor=profesor, cursos=cursos)

def eliminar_profesor(id):
    con = models.conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM profesores WHERE id_profesor=%s", (id,))
    con.commit()
    con.close()
    return redirect(url_for('listar_profesores'))
