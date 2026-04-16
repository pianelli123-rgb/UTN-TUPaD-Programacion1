operador = input("Ingrese el nombre del operador: ").strip()
while not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ").strip()

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

while True:
    print("1.Reservar turno")
    print("2.Cancelar turno(por nombre)")
    print("3.Ver agenda del dia")
    print("4.Ver resumen general")
    print("5.cerrar sistema")
    
    opcion = input("Ingrese una opcion del menu: ")
    
    if not opcion.isdigit():
        print("la opcion debe ser numerica")
        continue
    
    opcion = int(opcion)
    
    if opcion == 1:
        reserva = input("Ingrese el nombre para reservar el turno: ").strip().upper()
        if not reserva.isalpha():
            print("El nombre solo debe contener letras")
            continue
                
        dia = input("1 para lunes y 2 para martes: ")
        reservado = False
        repetido = False    
        if dia == "1":
            if reserva == lunes1 or reserva == lunes2 or reserva == lunes3 or reserva == lunes4:
                repetido = True
            if lunes1 == "":
                lunes1 = reserva
                reservado = True
            elif lunes2 == "":
                lunes2 = reserva
                reservado = True
            elif lunes3 == "":
                lunes3 = reserva
                reservado = True

            elif lunes4 == "":
                lunes4 = reserva
                reservado = True
                
            if repetido:
                print("el paciente ya tiene turno ese dia")
            elif reservado:
                print("el turno de lunes se ha reservado correctamente")
            else:
                print("el turno de lunes ya esta ocupado")    
              
        elif dia == "2":
            if reserva == martes1 or reserva == martes2 or reserva == martes3:
                repetido = True
            if martes1 == "":
                martes1 = reserva
                reservado = True
            elif martes2 == "":
                martes2 = reserva
                reservado = True
            elif martes3 == "":
                martes3 = reserva
                reservado = True
            if repetido:
                print("el paciente ya tiene turno ese dia")
            elif reservado:
                print("el turno de martes reservo correctamente")
            else:
                print("el turno de martes ya esta ocupado")
        else:
            print("debe ingresar un dia que sea valido")
            
    elif opcion == 2:
        paciente = input("Ingrese el nombre a cancelar: ").strip().upper()

        if not paciente.isalpha():
            print("El nombre solo debe contener letras")
            continue

        dia = input("1 para lunes y 2 para martes: ")

        cancelado = False 
        if dia == "1":
            if paciente == lunes1:
                lunes1 = ""
                cancelado = True
            elif paciente == lunes2:
                lunes2 = ""
                cancelado = True
            elif paciente == lunes3:
                lunes3 = ""
                cancelado = True
            elif paciente == lunes4:
                lunes4 = ""
                cancelado = True
        elif dia == "2":
            if paciente == martes1:
                martes1 = ""
                cancelado = True
            elif paciente == martes2:
                martes2 = ""
                cancelado = True
            elif paciente == martes3:
                martes3 = ""
                cancelado = True
        if cancelado:
                print("turno cancelado correctamente")
        else:
                print("este nombre no tiene turno reservado")
        
    elif opcion == 3:
        dia = input("1 para lunes y 2 para martes: ")
        
        if dia == "1":
            print("Agenda del dia lunes: ")
            print(f"Turno 1: {lunes1 if lunes1 else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 else '(libre)'}")
        elif dia == "2":
            print("Agenda del dia martes: ")
            print(f"Turno 1: {martes1 if martes1 else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 else '(libre)'}")
        else:
            print("Ingrese un dia valido")
        continue
    elif opcion == 4:
        dia_lunes = 0
        dia_martes = 0

        if lunes1 != "": dia_lunes += 1
        if lunes2 != "": dia_lunes += 1
        if lunes3 != "": dia_lunes += 1
        if lunes4 != "": dia_lunes += 1

        if martes1 != "": dia_martes += 1
        if martes2 != "": dia_martes += 1
        if martes3 != "": dia_martes += 1

        print("\nResumen general")
        print(f"Lunes: {dia_lunes} turnos ocupados, {4 - dia_lunes} disponibles")
        print(f"Martes: {dia_martes} turnos ocupados, {3 - dia_martes} disponibles")
      

        if dia_lunes > dia_martes:
            print("El día con más turnos es lunes")
        elif dia_martes > dia_lunes:
            print("El día con más turnos es martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos")
        
    elif opcion == 5:
        print(f"Sistema de turnos cerrado por operador: {operador}")
        break
    else:
        print("Ingrese una opcion valida")
        