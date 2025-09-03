
#tabla de multiplicar

valor_a=1
valor_b=1
resultado=0

for i in range(12):
    valor_b=1 
    for i in range(12):
        resultado=valor_a*valor_b
        print(valor_a,"X",valor_b,"=",resultado)
        valor_b+=1
    valor_a+=1

       
# validar numeros primos

numero=1

if numero%2==0:
    print('No es número primo')
else:
    print('Es número primo')

# 20 primero numeros primos


numero=1

for i in range(40):
    numero+=1
    if numero%2!=0:
        print(numero)


# entrada de datos

nombre= input("Por favor ingresa tu nombre\n")
apellido=input("Por favor ingresa tu apellido\n")
edad=input("Por favor ingresa tu edad\n")

print("Mi nombre es:",nombre,"\nMi apellido es:",apellido,"\nMi edad es:",edad)


# tienda de articulos

articulos_comprados=[]


while True:
    print("Tienda de artículos Alex\n")
    print("Por favor escoja una de las siguientes opciones")
    print("1. Comprar\n2. Pagar\n3. Salir")


    opcion=int(input("Ingrese una opción: "))

    match opcion:
        case 1:
            comprando=True
            while comprando:
                print("\n--- Menú de Compras ---")
                print("1. Producto A\n2. Producto B\n3. Regresar")

                opcion_compra = int(input("Ingrese una opción: "))
                
                producto_a=10
                producto_b=15
                
                match opcion_compra:
                    case 1:
                        print("Has escogido Producto A $10\n")
                        articulos_comprados.append(("Producto A", producto_a))
                        decision = input("¿Desea continuar comprando? (s/n): ")
                        match decision.lower():
                            case "s":
                                continue
                            case "n":
                                comprando = False
                            case _:
                                print("Opción no válida")
                    case 2:
                        print("Has escogido Producto B $15\n")
                        articulos_comprados.append(("Producto B", producto_b))
                        decision = input("¿Desea continuar comprando? (s/n): ")
                        match decision.lower():
                            case "s":
                                continue
                            case "n":
                                comprando = False
                            case _:
                                print("Opción no válida")
                    case 3:
                        print("Regresando al menú principal")
                        comprando=False
                    case _:
                        print("Opción no válid en el menú de compras\n")
        case 2:
            print("Pagar")
            for articulo in articulos_comprados:
                print(f"{articulo[0]}: ${articulo[1]}")
            total = sum(articulo[1] for articulo in articulos_comprados)
            print(f"Total a pagar: ${total}\n")
            articulos_comprados.clear()
            print("Gracias por su compra. Regresando al menú principal...\n")
        case 3:
            print("Saliendo...")
            break
        case _:
            print("Opción no válida")


"""















        






