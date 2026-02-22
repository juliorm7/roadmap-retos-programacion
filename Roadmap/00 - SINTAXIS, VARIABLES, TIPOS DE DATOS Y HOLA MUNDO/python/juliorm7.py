'''/*
 *
 * EJERCICIO:
 * - Crea un comentario en el código y coloca la URL del sitio web oficial del
 *   lenguaje de programación que has seleccionado.
 * - Representa las diferentes sintaxis que existen de crear comentarios
 *   en el lenguaje (en una línea, varias...).
 * - Crea una variable (y una constante si el lenguaje lo soporta).
 * - Crea variables representando todos los tipos de datos primitivos
 *   del lenguaje (cadenas de texto, enteros, booleanos...).
 * - Imprime por terminal el texto: "¡Hola, [y el nombre de tu lenguaje]!"
 *
 */'''

# link oficial de Phyton es  https://www.python.org/
# Esto es un comentario de una sola línea

'''Comentario en multi lineas,
   con comillas triples.'''
# Variables:
int_var = 5 #variable typo entero
float_var = 14.16333 #variable float  
bool_var = True # variable Boolean
string_var = 'cadena de texto' #variable string

'''En Python, no existen constantes nativas que 
impidan técnicamente la modificación de un valor, 
a diferencia de otros lenguajes. 
Sin embargo, se representan mediante una 
convención de nomenclatura: 
se escriben los nombres completamente en 
mayúsculas (usando snake_case con guiones 
bajos si es necesario) para indicar que no 
deben cambiarse, ej. PI = 3.14159'''

VELOCIDAD_LUZ = 299792458 #declarando una constante
print('La Velocidad de la luz es =', VELOCIDAD_LUZ, 'km/seg')
#ver los tipos de variables
print(type(int_var))
print(type(float_var))
print(type(bool_var))
print(type(string_var))

print("¡Hola, Python!")




