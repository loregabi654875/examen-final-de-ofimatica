while True:
    usuario = input("ingresa tu nombre de usuario")
    
    usuario_limpio = usuario.strip().lower()
    
if usuario_limpio == "fin":
       print("programa finalizado")
else:
       print("hola, {usuario.strip()}")