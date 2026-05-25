# Laura Vanessa Gonzalez Perez
# Grupo 213022_63
# Fundamentos de Programación
# Código fuente: Autoría propia

# Matriz de títulos audiovisuales
videoteca = [
    ["Inception", 2010, 9, "Ciencia Ficción"],
    ["Avatar", 2009, 8, "Acción"],
    ["Dune", 2021, 9, "Ciencia Ficción"],
    ["Barbie", 2023, 7, "Comedia"],
    ["Oppenheimer", 2023, 10, "Drama"],
    ["The Batman", 2022, 8, "Acción"],
    ["Interstellar", 2014, 10, "Ciencia Ficción"]
]

# Función para contar títulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, año_limite):
    contador = 0

    for titulo in matriz:
        if titulo[2] >= calificacion_minima and titulo[1] >= año_limite:
            contador += 1

    return contador


# Datos de prueba
calificacion = 8
año = 2020

# Resultado
resultado = contar_titulos(videoteca, calificacion, año)

print("Cantidad de títulos que cumplen los criterios:", resultado)
input("Presiona Enter para salir...")