while True:
    contraseña = input("ingresa una contraseña: ")

    contraseña_limpia = contraseña.strip()

    if contraseña_limpia == "12345":
        print("contraseña insegura, ingresa otra. ")
    else:
        print("acceso concedido. ")
        break