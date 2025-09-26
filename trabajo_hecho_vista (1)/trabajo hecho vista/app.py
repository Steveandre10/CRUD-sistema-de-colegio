from flask import Flask
from controllers import cursos_controller, estudiantes_controller, profesores_controller
import models

app = Flask(__name__)

# Crear tablas si no existen
models.crear_tablas()

# Rutas de cursos
app.add_url_rule('/', view_func=cursos_controller.index)
app.add_url_rule('/cursos', view_func=cursos_controller.listar_cursos)
app.add_url_rule('/cursos/agregar', view_func=cursos_controller.agregar_curso, methods=['GET','POST'])
app.add_url_rule('/cursos/editar/<int:id>', view_func=cursos_controller.editar_curso, methods=['GET','POST'])
app.add_url_rule('/cursos/eliminar/<int:id>', view_func=cursos_controller.eliminar_curso)

# Rutas de estudiantes

app.add_url_rule('/estudiantes', view_func=estudiantes_controller.listar_estudiantes)
app.add_url_rule('/estudiantes/agregar', view_func=estudiantes_controller.agregar_estudiante, methods=['GET','POST'])
app.add_url_rule('/estudiantes/editar/<int:id>', view_func=estudiantes_controller.editar_estudiante, methods=['GET','POST'])
app.add_url_rule('/estudiantes/eliminar/<int:id>', view_func=estudiantes_controller.eliminar_estudiante)

# Rutas de profesores

app.add_url_rule('/profesores', view_func=profesores_controller.listar_profesores)
app.add_url_rule('/profesores/agregar', view_func=profesores_controller.agregar_profesor, methods=['GET', 'POST'])
app.add_url_rule('/profesores/editar/<int:id>', view_func=profesores_controller.editar_profesor, methods=['GET', 'POST'])
app.add_url_rule('/profesores/eliminar/<int:id>', view_func=profesores_controller.eliminar_profesor)
if __name__ == '__main__':
    app.run(debug=True)
