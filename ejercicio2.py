comentario = input("ingrese un comentario sobre el producto")

comentario_limpio = comentario.lower()
if "malo" in comentario_limpio:
    print("tu comentario, no cumple con las normas, intenta de nuevo.")
else:
    print("comentario publicado con exito.")
    