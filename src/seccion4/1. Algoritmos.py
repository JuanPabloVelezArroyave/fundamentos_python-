
#1. Puntaje total

p1 = float(input("Puntos nivel 1: "))
p2 = float(input("Puntos nivel 2: "))
p3 = float(input("Puntos nivel 3: "))
puntaje_total = p1 + p2 + p3
print("Puntaje total:", puntaje_total)

#2. Tiempo total en segundos

horas = int(input("Horas jugadas: "))
minutos = int(input("Minutos jugados: "))
segundos = int(input("Segundos jugados: "))
total_segundos = (horas * 3600) + (minutos * 60) + segundos
print("Tiempo total en segundos:", total_segundos)

#3. Daño total causado

d1 = float(input("Daño ataque 1: "))
d2 = float(input("Daño ataque 2: "))
d3 = float(input("Daño ataque 3: "))
dano_total = d1 + d2 + d3
print("Daño total causado:", dano_total)

#4. Experiencia acumulada

exp1 = float(input("XP misión 1: "))
exp2 = float(input("XP misión 2: "))
exp3 = float(input("XP misión 3: "))
exp_total = exp1 + exp2 + exp3
print("Experiencia total:", exp_total)

#5. Porcentaje de vida restante

vida_max = float(input("Vida máxima: "))
vida_actual = float(input("Vida actual: "))
pct_vida = (vida_actual / vida_max) * 100
print("Vida restante:", round(pct_vida, 1), "%")

#6. Oro recolectado

o1 = float(input("Oro misión 1: "))
o2 = float(input("Oro misión 2: "))
o3 = float(input("Oro misión 3: "))
oro_total = o1 + o2 + o3
print("Oro total acumulado:", oro_total)

#7. Velocidad promedio de vehículo

distancia = float(input("Distancia recorrida (m): "))
tiempo = float(input("Tiempo tomado (s): "))
velocidad = distancia / tiempo
print("Velocidad promedio:", round(velocidad, 2), "m/s")

#8. Costo de mejoras

m1 = float(input("Costo mejora 1: "))
m2 = float(input("Costo mejora 2: "))
m3 = float(input("Costo mejora 3: "))
costo_total = m1 + m2 + m3
print("Costo total de mejoras:", costo_total)

#9. Tiempo restante de misión

tiempo_mision = float(input("Tiempo total de la misión (min): "))
tiempo_pasado = float(input("Tiempo transcurrido (min): "))
tiempo_restante = tiempo_mision - tiempo_pasado
print("Tiempo restante:", tiempo_restante, "minutos")

#10. Nivel promedio del equipo

n1 = int(input("Nivel jugador 1: "))
n2 = int(input("Nivel jugador 2: "))
n3 = int(input("Nivel jugador 3: "))
nivel_promedio = (n1 + n2 + n3) / 3
print("Nivel promedio del equipo:", round(nivel_promedio, 1))

#11. Daño crítico

dano_base = float(input("Daño base del ataque: "))
multiplicador = float(input("Multiplicador crítico (ej. 1.5): "))
dano_critico = dano_base * multiplicador
print("¡GOLPE CRÍTICO! Daño causado:", dano_critico)

#12. Conversión de minutos a horas y minutos

minutos_totales = int(input("Tiempo total jugado en minutos: "))
horas = minutos_totales // 60
minutos_restantes = minutos_totales % 60
print("Tiempo jugado:", horas, "horas y", minutos_restantes, "minutos")

#13. Porcentaje de misiones completadas

misiones_totales = int(input("Misiones totales: "))
misiones_hechas = int(input("Misiones completadas: "))
pct_misiones = (misiones_hechas / misiones_totales) * 100
print("Progreso de misiones:", round(pct_misiones, 1), "%")

#14. Costo de objetos en tienda

obj1 = float(input("Precio objeto 1: "))
obj2 = float(input("Precio objeto 2: "))
obj3 = float(input("Precio objeto 3: "))
total_tienda = obj1 + obj2 + obj3
print("Costo total en tienda:", total_tienda)

#15. Tiempo promedio de partida

t1 = float(input("Tiempo partida 1 (min): "))
t2 = float(input("Tiempo partida 2 (min): "))
t3 = float(input("Tiempo partida 3 (min): "))
tiempo_promedio = (t1 + t2 + t3) / 3
print("Tiempo promedio de partida:", round(tiempo_promedio, 2), "minutos")

#16. Porcentaje de enemigos derrotados

enemigos_totales = int(input("Total de enemigos: "))
enemigos_caidos = int(input("Enemigos derrotados: "))
pct_enemigos = (enemigos_caidos / enemigos_totales) * 100
print("Enemigos derrotados:", round(pct_enemigos, 1), "%")
