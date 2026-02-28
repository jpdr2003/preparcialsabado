def acceder_plataforma(documento_bd, contraseña_bd, numeroIntentos):
    for intento in range(1,numeroIntentos+1):
        documento_Digitado=input("documento: ")
        contraseña_Digitada=input("contraseña: ")
        if documento_Digitado==documento_bd and contraseña_Digitada==contraseña_bd:
            print("bienvenido 👍")
            return True
        else:
            print("upss revisa 😒")
    return False

acceder_plataforma("123","admin",3)