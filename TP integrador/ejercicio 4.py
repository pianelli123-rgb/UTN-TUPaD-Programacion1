energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar = 0
agente = input("Ingrese el nombre del agente: ").strip()
while not agente.isalpha():
    print("Intente solo letras")
    agente = input("Ingrese el nombre del agente: ").strip()
print(f"Bienvendio {agente}. tienes que abrir las 3 cerraduras de la boveda ")
bloqueado = False
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:
    print(f"Agente: {agente}")
    print(f"Energia: {energia}")
    print(f"Tiempo restante {tiempo}")
    print(f"Cerraduras abiertas {cerraduras_abiertas}")
    if alarma:
        print("Alarma: ACTIVADA")
    else:
        print("Alarma: Desactivada")
    print(f"Codigo parcial: {codigo_parcial}")
    print("-----------------------------------------------")
    print("----SELECCIONE LA ACCION QUE DESEA CUMPLIR----")
    print("-----------------------------------------------")
    print("1.Forzar cerradura")
    print("Cuesta 20 de energia y 2 de tiempo")
    print("2.Hackear el panel")
    print("Cuesta 10 de energia y 3 de tiempo")
    print("3.Descansar")
    print("Otorga 15 de energia con un maximo de 100, cuesta 1 de tiempo y si la alarma esta ON 10 cuesta 10 de energia")
    opcion = input("Seleccione el numero: ").strip()
    
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: ingrese un numero valido entre 1 y")
        opcion =input("elija una opcion entre 1 y 3")
    opcion = int(opcion)
    
    if opcion == 1:
        forzar += 1
        energia -= 20
        tiempo -= 2
        
        if energia <40 and not alarma:
            numero = input("riesgo de alarma: elija un numero entre 1 y 3: ").strip()
        
            while not numero.isdigit() or int(numero) <1 or int(numero) > 3:
                print("error ingrese un numero valido entre 1 y 3")
                numero = input("riesgo de alarma: elija un numero entre 1 y 3: ").strip()
            numero = int(numero)
        
            if numero == 3:
                alarma = True
                print("////se activo la alarma\\\\")
        if forzar == 3:
            alarma = True
            print("la cerradura se atasco por intentar forazarla 3 veces, alarma activada")
        else:
            if not alarma:
                cerraduras_abiertas +=1
                print("lograste forzar la cerrdura, =1 cerradura abierta")
            else:
                print("No puedes abrir la puerta cuando la alarma este activada")
    elif opcion == 2:
        forzar = 0
        energia -= 10
        tiempo -= 3

        print("Iniciando hackeo del panel...")
        for paso in range(1, 5):
            print(f"Progreso de hackeo: paso {paso}/4")
            codigo_parcial += "A" 

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡El código ha sido suficiente! Se abre una cerradura automáticamente.")

    elif opcion == 3:
        forzar = 0  
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
            print("La alarma está activa: pierdes 10 de energía extra al descansar.")

        print("Has descansado. Energía parcialmente recuperada.")

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True
        print("\n¡El sistema se ha bloqueado por la alarma con poco tiempo restante!")
        break

    if cerraduras_abiertas == 3:
        break
    if energia <= 0 or tiempo <= 0:
        break
print("\n===== FIN DEL JUEGO =====")
print("Estado final:")
print("Energía:", energia)
print("Tiempo:", tiempo)
print("Cerraduras abiertas:", cerraduras_abiertas, "/3")

if alarma:
    print("Alarma: ACTIVADA")
else:
    print("Alarma: Desactivada")


if cerraduras_abiertas == 3:
    print("¡VICTORIA! Has logrado abrir la bóveda a tiempo.")
elif bloqueado:
    print("DERROTA: El sistema se bloqueó por la alarma.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA: Te has quedado sin recursos (energía o tiempo).")
else:
    print("DERROTA: No se cumplieron las condiciones para abrir la bóveda.")