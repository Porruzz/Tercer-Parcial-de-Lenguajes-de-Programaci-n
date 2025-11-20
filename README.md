README – Tercer Parcial de Lenguajes de Programación
1. Introducción

Este proyecto corresponde al tercer parcial de la asignatura Lenguajes de Programación.
Los objetivos del parcial son:

Modelar una gramática de atributos para un mini-lenguaje SQL que realice operaciones CRUD.

Diseñar una gramática para un lenguaje de matrices que permita resolver el producto punto entre dos matrices de diferentes dimensiones.

Implementar esa gramática de matrices en ANTLR, usando Python como lenguaje objetivo, y demostrar su funcionamiento.

Todo el desarrollo se probó en Kali Linux.

2. Punto 1 – Gramática de Atributos para SQL (CRUD)

Para este punto se implementó una función en Python que construye en memoria una gramática de atributos para un mini-lenguaje SQL.
La función:

Define los no terminales y terminales del lenguaje.

Agrega las producciones para:

SELECT

INSERT

UPDATE

DELETE
(además de algunos comandos de definición como CREATE TABLE, DROP INDEX, etc.).

Registra los atributos de cada símbolo, por ejemplo:

sql → reconstrucción de la sentencia SQL.

ok → verificación semántica (si la sentencia es válida respecto al entorno).

env → entorno con tablas y columnas.

lexema, valor, tipo para manejar identificadores y valores.

Añade reglas semánticas de ejemplo, como:

Select.sql para armar el texto final del SELECT.

Select.ok para validar existencia de tabla y columnas.

ExprComparacion.ok para revisar compatibilidad de tipos.

El código de este punto está en:

punto1_sql_atributos/attribute_grammar.py


Al ejecutarlo, se imprime una descripción legible de toda la gramática de atributos.

3. Punto 2 – Gramática para un Lenguaje de Matrices

En el segundo punto se diseñó una gramática para un lenguaje sencillo que trabaja con matrices.
El lenguaje permite:

Declarar matrices:

MATRIX A[2,3] = [[1,2,3],[4,5,6]];
MATRIX B[3,2] = [[7,8],[9,10],[11,12]];


Declarar matrices vacías:

MATRIX C;


Realizar el producto punto / multiplicación de matrices con *:

C = A * B;


Imprimir matrices:

PRINT C;


Esta gramática se escribió en ANTLR en el archivo:

punto2_3_matrices_antlr/MatrixLang.g4

4. Punto 3 – Implementación en ANTLR (Python)

Usando la gramática MatrixLang.g4, se generó el analizador con ANTLR y se implementó un visitor en Python que:

Lleva un entorno de variables (nombre → matriz).

Convierte los literales como [[1,2],[3,4]] a listas de listas de enteros.

Verifica que las dimensiones sean compatibles antes de multiplicar matrices.

Calcula el producto punto con la fórmula clásica:

𝐶
[
𝑖
]
[
𝑗
]
=
∑
𝑘
𝐴
[
𝑖
]
[
𝑘
]
×
𝐵
[
𝑘
]
[
𝑗
]
C[i][j]=
k
∑
	​

A[i][k]×B[k][j]

Permite imprimir el resultado en consola.

Los archivos importantes de esta parte son:

MatrixLang.g4 → gramática del lenguaje.

MatrixEvaluator.py → visitor que ejecuta el lenguaje.

main.py → punto de entrada para correr un programa .mtx.

example.mtx → programa de ejemplo que realiza un producto punto.

5. Estructura del Proyecto
tercer_parcial_lp/
 ├── punto1_sql_atributos/
 │     ├── attribute_grammar.py
 │     └── salida_punto1.txt      # salida generada (opcional)
 │
 └── punto2_3_matrices_antlr/
       ├── MatrixLang.g4          # gramática ANTLR del lenguaje de matrices
       ├── MatrixEvaluator.py     # visitor en Python
       ├── main.py                # punto de entrada
       ├── example.mtx            # programa de prueba
       ├── MatrixLangLexer.py     # generados por ANTLR
       ├── MatrixLangParser.py
       ├── MatrixLangVisitor.py
       └── otros archivos generados por ANTLR

6. Cómo Ejecutar el Proyecto (en Kali Linux)
6.1. Requisitos

Tener instalado Python 3

Tener instalado ANTLR4 y el runtime de Python

Ejemplo de instalación rápida (si se requiere):

sudo apt install default-jre python3-pip
pip3 install antlr4-python3-runtime


Y tener el comando antlr4 disponible (puede estar como alias o script).

6.2. Punto 1 – Ejecutar la Gramática de Atributos SQL

Ir a la carpeta del punto 1:

cd ~/Escritorio/tercer_parcial_lp/punto1_sql_atributos


Ejecutar el script:

python3 attribute_grammar.py > salida_punto1.txt


Ver la salida:

less salida_punto1.txt


En ese archivo aparece toda la definición de la gramática de atributos:
no terminales, terminales, producciones, atributos y reglas semánticas de ejemplo.

6.3. Puntos 2 y 3 – Ejecutar el Lenguaje de Matrices con ANTLR

Ir a la carpeta del punto 2 y 3:

cd ~/Escritorio/tercer_parcial_lp/punto2_3_matrices_antlr


(Solo si es necesario regenerar) Generar el código de ANTLR para Python:

antlr4 -Dlanguage=Python3 -visitor MatrixLang.g4


Esto crea archivos como MatrixLangLexer.py, MatrixLangParser.py, MatrixLangVisitor.py, etc.

Ejecutar el programa de ejemplo:

python3 main.py example.mtx


El resultado esperado es:

C =
   [58, 64]
   [139, 154]


Este resultado corresponde al producto punto entre las matrices:

A de tamaño 2×3

B de tamaño 3×2

Lo cual confirma que el lenguaje y la implementación en ANTLR funcionan correctamente.

7. Conclusión

Con este proyecto se cumplen los tres numerales del parcial:

Se modeló una función que genera una gramática de atributos para un mini-lenguaje SQL CRUD.

Se diseñó una gramática formal para un lenguaje de matrices que soporta producto punto.

Se implementó dicha gramática en ANTLR, con target Python, y se desarrolló un visitor que ejecuta programas escritos en ese lenguaje.

Además de cumplir el enunciado, el proyecto deja una base clara para extender el lenguaje con más operaciones matriciales o reglas semánticas adicionales en el futuro.
