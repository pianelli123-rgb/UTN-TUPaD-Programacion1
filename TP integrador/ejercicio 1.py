nombre = input("cliente: ").strip()

while nombre =="" or not nombre.isalpha():
    print("Error: ingrese el nombre correctamente")
    nombre = input("cliente: ").strip()
    
cantidad = input("ingresa la cantidad de productos: ").strip()

while not cantidad.isdigit() or int(cantidad) == 0:  
    print("Error: ingrese un numero entero positivo mayor a cero")
    cantidad = input("ingresa la cantidad de productos: ").strip()
    
cantidad = int(cantidad)
total_sin_descuento = 0
total_con_descuento = 0.0


for i in range(1,cantidad+1):
    precio = input(f"producto {i} - precio: ").strip()
    
    while not precio.isdigit() or int(precio) ==0:
        print("Error: el precio debe ser un entero positivo")
        precio = input(f"producto {i} precio: ").strip()
        
    precio = int(precio)
    
    desc = input("Descuento S/N: ").strip().lower()
    
    while desc != "s" and desc != "n":
        print("Error: ingrese S para si o N para no")
        desc = input("Descuento S/N: ").strip().lower()

    total_sin_descuento += precio
        
    if desc == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio
        
    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print()
print(f"Total sin descuento: {total_sin_descuento:.2f}")
print(f"total con descuento: {total_con_descuento:.2f}")
print(f"ahorro total: ${ahorro:.2f}")
print(f"promedio : $ {promedio:.2f}")
