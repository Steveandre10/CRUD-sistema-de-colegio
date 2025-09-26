import mysql.connector

# Configuración de conexión
config = {
    "host": "localhost",
    "user": "root",        # Cambiar según configuración
    "password": "",        # Cambiar según configuración
    "database": "instituto" # La BD debe existir previamente
}

def conectar():
    return mysql.connector.connect(**config)

def crear_tablas():
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS cursos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            descripcion TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            correo VARCHAR(100) NOT NULL,
            curso_id INT,
            FOREIGN KEY (curso_id) REFERENCES cursos(id) ON DELETE SET NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS profesores (
            id_profesor INT AUTO_INCREMENT PRIMARY KEY,
            nombre_profesor VARCHAR(100) NOT NULL,
            correo_profesor VARCHAR(100) NOT NULL,
            curso_id INT,
            FOREIGN KEY (curso_id) REFERENCES cursos(id) ON DELETE SET NULL
        )
    """)
    

    con.commit()
    con.close()
