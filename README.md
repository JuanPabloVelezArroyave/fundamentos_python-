# Categoría 1: La Lógica de Prioridad (Jerarquía de Operaciones)
Para que Python no se confunda al resolver operaciones complejas, sigue un orden estricto de izquierda a derecha.

El escenario real: Piensa en preparar un café. No puedes servir el agua en la taza antes de poner el filtro y el café molido. Hay un orden natural para que el resultado sea el correcto.
En Python, el orden de evaluación es el siguiente:
1. Paréntesis (): Rompen cualquier regla y se resuelven primero.
2. Potencias **: Tienen la segunda mayor prioridad.
3. Multiplicación *, División / y Módulo %: Tienen la misma prioridad y se evalúan de izquierda a derecha.
4. Suma + y Resta -: Se calculan al final, también de izquierda a derecha.


# Categoría 2: Soluciones en Python y Salidas Esperadas
A continuación, documentamos los patrones clave de los ejercicios con su código, lógica aplicada y el resultado real en la consola:

1. Operaciones Combinadas Básicas

Código Python
# Ejercicio 2
resultado = 8 / 2 + 4 * 3
print("Resultado 2:", resultado)
Lógica: Se resuelve la división (8 / 2 = 4.0) y la multiplicación (4 * 3 = 12) primero. Finalmente se suman.

Salida en consola: Resultado 2: 16.0

2. Uso de Paréntesis para Cambiar la Prioridad

Código Python
# Ejercicio 3
resultado = (7 + 3) * 2 - 5
print("Resultado 3:", resultado)
Lógica: El paréntesis fuerza a sumar primero (7 + 3 = 10). Luego se multiplica por 2 (20) y se resta 5.

Salida en consola: Resultado 3: 15

3. Exponentes y Múltiples Niveles

Código Python
# Ejercicio 7
resultado = 5 * 2 ** 3
print("Resultado 7:", resultado)

# Ejercicio 10
resultado = (8 + 2) * 3 ** 2
print("Resultado 10:", resultado)
Lógica Ejercicio 7: La potencia 2 ** 3 da 8, y luego se multiplica por 5.

Lógica Ejercicio 10: Se resuelve el paréntesis (10) y la potencia (3 ** 2 = 9) antes de multiplicar ambos resultados (10 * 9).

Salidas en consola:

Resultado 7: 40

Resultado 10: 90

4. Operador Módulo (Residuo)
Código Python
# Ejercicio 9
resultado = 10 % 3 + 2 * 5
print("Resultado 9:", resultado)
Lógica: El módulo 10 % 3 calcula cuánto sobra al dividir 10 entre 3 (sobra 1). La multiplicación 2 * 5 da 10. La suma final es 1 + 10.

Salida en consola: Resultado 9: 11

# Categoría 3: Consejos Prácticos para tu Código
1. Tener cuidado con la división: Siempre que usas el operador /, Python transforma el resultado en un número decimal (float), aunque la división sea exacta (por ejemplo, 8 / 2 produce 4.0, no 4).
2. Agrupa con intención: Si escribes una fórmula larga en un proyecto real, usa paréntesis aunque no sean estrictamente necesarios. Esto hace que tu código sea mucho más fácil de leer para otros programadores.