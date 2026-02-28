def clasificarNivelAgua(nivel_promedio):
    if nivel_promedio>0 and nivel_promedio<=250:
        print(f"nivel de agua muy bajo, porfavor apague turbinas,el nivel fue:{nivel_promedio}")
    elif nivel_promedio>250 and nivel_promedio<=400:
        print(f"nivel de agua muy optimo,el nivel fue:{nivel_promedio}")
    elif nivel_promedio>400:
        print(f"nivel de agua muy maximo, precaucion: el nivel fue:{nivel_promedio}")
    else:
        print("nivel de agua no permitido")