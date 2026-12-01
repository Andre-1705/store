=====================================================================
 SISTEMA DE INVENTARIO DE PRODUCTOS - Trabajo Final Integrador
 Curso: Iniciación a la Programación con Python
=====================================================================

1) DESCRIPCIÓN
   Aplicación de consola para administrar el inventario de una tienda:
   registro, listado, actualización de stock, eliminación, búsqueda y
   reporte de productos con bajo stock. Los datos se guardan de forma
   permanente en una base de datos SQLite (inventario.db), que el
   programa crea automáticamente la primera vez que se ejecuta.

2) REQUISITOS
   - Python 3.10 o superior (el menú usa la estructura match/case).
   - No hace falta instalar ninguna librería externa: sqlite3 forma
     parte de la librería estándar de Python.

3) CÓMO EJECUTAR
   1. Abrir una terminal en la carpeta del proyecto.
   2. Ejecutar el siguiente comando:
         python inventario.py
   3. Aparecerá el menú principal con las opciones. Al iniciar se pide
      el nombre del usuario como bienvenida.

4) FUNCIONALIDADES IMPLEMENTADAS
   1. Registro de productos: pide nombre, descripción, cantidad,
       precio y categoría. Todos los ingresos se validan antes de
       guardar (textos no vacíos, enteros con mínimo, precios
       decimales mayores que cero; se acepta coma o punto decimal).
   2. Visualización de productos: lista todos los productos del
       inventario mostrando ID, nombre, descripción, cantidad,
       precio y categoría.
   3. Actualización de stock: modifica la cantidad disponible de un
       producto buscándolo por su ID (muestra el stock actual antes
       de pedir el nuevo valor).
   4. Eliminación de productos: borra un producto por su ID, después
       de mostrarlo y pedir confirmación (s/n) al usuario.
   5. Búsqueda de productos: por ID (coincidencia exacta) y, como
       implementación opcional del enunciado, también por nombre o
       por categoría con coincidencias parciales, sin distinguir
       mayúsculas de minúsculas (ejemplo: 'fideo' encuentra 'Fideos').
   6. Reporte de bajo stock: lista los productos cuya cantidad es
       igual o inferior a un límite que ingresa el usuario, ordenados
       de menor a mayor stock, e informa el total encontrado.

5) ESTRUCTURA DE CAPAS
Capa 1: Base de datos 
def conectar_bd():
def crear_tabla(conexion):

Capa 2: Validación 
def pedir_entero(mensaje, minimo=0):    
def pedir_nombre(mensaje):              
def pedir_flotante(mensaje):            
def pedir_confirmacion(mensaje):        

Capa 3: Operaciones (una por feature) 
def agregar_producto(conexion, cursor):      
def actualizar_cantidad(conexion, cursor):  
def borrar_producto(conexion, cursor):       
def listar_productos(cursor):                
def buscar_por_id(cursor):                   
def buscar_por_texto(cursor):                
def reporte_bajo_stock(cursor):              
def mostrar_producto(producto):              

Capa 4: Interfaz 
def mostrar_menu():
def main():

6) BASE DE DATOS (inventario.db)
   Tabla 'productos':
     - id          INTEGER, clave primaria autoincremental
     - nombre      TEXT, no nulo
     - descripcion TEXT
     - cantidad    INTEGER, no nulo
     - precio      REAL, no nulo
     - categoria   TEXT

7) ESTRUCTURA DEL CÓDIGO (inventario.py)
   - Import y constantes generales.
   - Funciones de base de datos: conexión, creación de tabla y
     helpers de lectura/escritura reutilizables.
   - Funciones de validación de entradas: pedir_texto, pedir_entero,
     pedir_flotante y pedir_confirmación.
   - Funciones de presentación: títulos de sección y formato de
     productos en pantalla.
   - Funcionalidades del enunciado: una función por operación
     (agregar, listar, actualizar, eliminar, buscar, reporte).
   - Menú principal dentro de main(), con el bucle que mantiene la
     aplicación activa hasta que se elige la opción 'Salir'.

8) NOTAS TÉCNICAS
   - Todas las consultas SQL usan parámetros (?) en lugar de
     concatenar valores, para prevenir la inyección de SQL.
   - La conexión usa row_factory = sqlite3.Row para acceder a las
     columnas por nombre y hacer el código más legible.
   - El código está modularizado en funciones con docstrings y
     comentarios en español que explican las partes clave, según los
     requisitos técnicos del enunciado.
