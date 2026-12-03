# Fase 5 
# Problema 1: Nivel de compromiso de las sesiones de clientes
# Autor: Karol Cerón- 


def clasificar_compromiso(duracion, clics):
    """Recibe la duración de la sesión (segundos) y el número de clics.
    Retorna la clasificación de compromiso: Alto, Bajo o Medio."""
    if duracion > 180 and clics > 8:
        clasificacion = "Alto"
    elif duracion < 60 or clics < 3:
        clasificacion = "Bajo"
    else:
        clasificacion = "Medio"

    return clasificacion


def main():
    # Matriz: [ID del cliente, Duración de la sesión (segundos), Número de clics]
    sesiones = [
        [101, 200, 10],   # Alto: más de 180 s y más de 8 clics
        [102, 45, 12],    # Bajo: menos de 60 s
        [103, 120, 5],    # Medio
        [104, 300, 2],    # Bajo: menos de 3 clics
        [105, 180, 9],    # Medio: 180 s no es mayor que 180
        [106, 90, 8],     # Medio: 8 clics no es mayor que 8
    ]

    
    for sesion in sesiones:  # recorre cada sesión
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"Cliente: {id_cliente} | Compromiso: {clasificacion}")


main()
