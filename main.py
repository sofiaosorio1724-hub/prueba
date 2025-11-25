from functions import validate_letters, validate_int ,register_purchase, create_product, read, update_product, deleteProduct, read_sales, most_sales, top
#I import functions

import time #returns the time
print("\nBienveni@ a la libreria / Sistema de inventario\n")

while True: 
    print("\nMenu Principal\n")
    print("\n 1. Gestion del inventario \n 2. Gestion de ventas \n 3. Reportes \n 4. Salir")
   
    try: 
        option = int(input("Ingrese una opcion: "))
        if option < 1 or option > 4:
            print("Error, valor incorrecto")
    except ValueError:
        print("No puedes ingresar texto.")

    if option == 1: 
        while True:
            print("\n-----Gestion de inventario-----")
            print("\n 1. Registrar un producto \n 2. Consultar productos \n 3. Actualizar producto \n 4. Eliminar un producto \n 5. Volver al menu principal")
            try:
                election = int(input("Ingrese una opcion: "))
                if election < 1 or election > 5:
                    print("Error, el valor es incorrecto")
            except ValueError:
                print("No puedes ingresar texto.")

            if election == 1:
                print("\n-----Registre el libro-----\n")
                title = validate_letters("Titulo: ")
                author = validate_letters("Autor: ")
                category = validate_letters("Categoria: ")
                price = validate_int("Precio: ", int)
                quantity = validate_int("Cantidad: ", int)
                create_product(title, author,category,price,quantity)
                print("Producto registrado correctamente. ")

            elif election == 2: 
                print("\n-----Consultar Inventario-----\n")
                read()

            elif election == 3:
                print("\n-----Actualizar Inventario-----\n")
                id = validate_int("Id del libro: ")
                title = validate_letters("Titulo: ")
                author = validate_letters("Autor: ")
                category = validate_letters("Categoria:")
                price = validate_int("Precio: ", int)
                quantity = validate_int("Cantidad: ")
                update_product(id, title, author,category,price,quantity)
            

            elif election == 4:
                print("\n-----Eliminar Libro en Inventario-----\n")
                id = input("Ingrese el id del producto: ")
                deleteProduct(id)

            elif election == 5:
                print("\nCargando Menu Anterior\n")
                break

    elif option == 2:
        while True:
            print("\n-----Gestion de ventas-----\n")
            print("\n 1. Registrar una venta \n 2. Consultar ventas \n 3. Volver al menu principal")
            try:
                election = int(input("Ingrese una opcion del menu: "))
                if election < 1 or election >3:
                    print("Error, el valor es incorrecto")
            except ValueError:
                print("No puedes ingresar texto.")
        
            if election == 1:
                total_Sales = 0
                read()             
                id = validate_int("Id del producto: ")
                current_time = time.strftime("%H:%M")
                client = validate_letters("Nombre del cliente: ")
                quantity = validate_int("Cantidad de libros: ") 
                date =  current_time
                discount = validate_int("Descuento: ",int)  
                register_purchase(id, client,quantity, date, discount)

            elif election == 2:
                read_sales()
            
            elif election == 3:
                print("\nCargando Menu Anterior\n")
                break
    elif option == 3:
        while True:
            print("\n-----Reportes-----\n")
            print("\n 1. Reporte completo \n 2. Volver al menu principal")
            try:
                election = int(input("Ingrese una opcion del menu: "))
                if election < 1 or election > 2:
                    print("Error, el valor es incorrecto")
            except ValueError:
                print("No puedes ingresar texto.")

            if election == 1:
                most_sales()
                top()
            elif election == 2:
                print("\nCargando Menu Anterio\n")
                break
    elif option == 4:
        print("Hasta Luego Usuari@")
        break
