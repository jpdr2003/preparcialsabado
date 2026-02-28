empleados=[]
def registro_empleado(id, nombre, documento, contraseña):
    empleado={
        "id": id,
        "nombre": nombre,
        "documento": documento,
        "contraseña": contraseña,
    }

    empleados.append(empleado)
    print("se registro con exito")

registro_empleado(1,"juan","123","contraseña")