usuario = input("Ingrese su nombre de usuario: ").strip()
clave = input("Ingrese su clave: ").strip()
intentos = 1

while intentos < 3 and (usuario != "alumno" or clave != "python123"):
    print("usuario o clave incorrectos, intente nuevamente")
    intentos += 1
    usuario = input("Ingrese su usuario: ").strip()
    clave = input("Ingrese su clave: ")
    
if usuario == "alumno" and clave == "python123":
    print("acceso concedido")
    while True:
        print("---MENU INTERACTIVO---")
        print("1. El estado de su inscripcion es:")
        print("2. Debe ingresar una clave nueva para actualizar su clave de forma definitiva")
        print("3. Salir del sistema")
        print("4. Continuar con el uso del sistema")
        
        opcion = input("Ingrese una opcion del menu: ")
        
        if not opcion.isdigit():
            print("la clave debe ser numerica")
            continue
    
        opcion = int(opcion)
        if opcion == 1:
            print("INSCRITO")
                        
        elif opcion == 2:
            nueva_clave = input("Ingrese su nueva clave(debe tener al menos 6 caracteres): ")
            if len(nueva_clave) < 6:
                    print("La clave es demasiado corta")
            else:
                clave_correcta = nueva_clave   
                print("La clave se actualizo de forma correcta")
                usuario = input("Ingrese su usuario: ").strip()
                clave = input("Ingrese su clave: ").strip()     
                if usuario == "alumno" and clave == clave_correcta:
                    print("Acceso concedido")
                
                else:
                    print("Clave incorrecta, acceso bloqueado")
                break
        elif opcion == 3:
            print("Gracias por usar el sistema")
            break
                
        elif opcion == 4:
            print(f" {usuario} Bienvenido al sistema")
            continue
else:
        print("Demasiados intentos, se bloquera el acceso")