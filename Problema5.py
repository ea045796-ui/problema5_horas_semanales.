# Fundamentos de programación
# Ejercicio 5: Calcular jornada laboral 


recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 9],
    ["Maria", 7, 8, 8, 7, 8],
    ["Pedro", 10, 9, 9, 8, 8]
]


def calcular_jornada(recurso):
    total = sum(recurso[1:6])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


def mostrar_resultados(recursos):
    print("\n" + "-" * 75)
    print(f"{'Nombre':<15}{'Lunes':<10}{'Martes':<10}{'Miercoles':<12}{'Jueves':<10}{'Viernes':<10}{'Total':<10}{'Jornada'}")
    print("-" * 95)

    for recurso in recursos:
        total, clasificacion = calcular_jornada(recurso)

        print(f"{recurso[0]:<15}{recurso[1]:<10}{recurso[2]:<10}{recurso[3]:<12}{recurso[4]:<10}{recurso[5]:<10}{total:<10}{clasificacion}")

    print("-" * 95)


mostrar_resultados(recursos)

