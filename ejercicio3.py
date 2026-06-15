frase = input("ingresa una frase: ")

if "triste" in frase.lower():
    nueva_frase = frase.lowe().replace("triste", "feliz")
    print("frase modificada: ", nueva_frase)
else:
    print("frase en mayusculas: ", frase.upper())