def calcular_promedio_agua(mediciones):
    if len(mediciones) == 0:
        return 0
    suma = sum(mediciones)
    promedio = suma / len(mediciones)
    return promedio
resultado= calcular_promedio_agua()
print("promedio del consumo de agua: ", resultado)