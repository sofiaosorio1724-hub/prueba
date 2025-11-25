import json 

file = "inventary.json"
saleFile = "sales.json"

def validate_letters(menssage):  #This makes it only have letters; otherwise, it throws an error.
    while True:
        name = input(menssage)
        
        if name.replace(" ", ""):
            return name
        else:
            print("El nombre no puede tener numeros ni caracteres especiales.")

def validate_int(menssage, tipe = int): #This function ensures that only integers are used; otherwise, it will throw an error.
    while True:
        try:
            return tipe(input(menssage))
        except ValueError:
            print(f"Error, debe ingresar:{tipe.__name__} ")

def files(): #This function reads files; if they don't exist, it throws an error.
    try: 
        with open (file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return{}
    
def save(data): 
    with open(file, "w") as f:
        json.dump(data,f, indent = 4)


def filesclient(): #It serves the same purpose as the previous one if it cannot find a file
    try: 
        with open (saleFile, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return{}

def save2(data2): #I use the function to save
    with open(saleFile, "w") as f:
        json.dump(data2,f, indent = 4)


def generar_id(data): #I use this function to assign an ID to what is saved.
    next_id = max([int(k) for k in data.keys()], default=0) + 1
    return str(next_id)

def create_product(tittle, author, category,price, quantity): #This function is used to save 
    data = files()

    new_id = generar_id(data)

    data[new_id] = {
        "title": tittle,
        "author": author,
        "category": category,
        "price": price,
        "quantity": quantity
    }
    print(f"Producto creado con ID: {new_id}")
    save(data)


def read(): #I use this function to read what's saved.
    data = files()
    if not data:
        print("No se ha subido nada")

    for key, info in data.items():
            print(f"\n {key}. Titulo: {info['title']} Autor: {info['author']} Categoria: {info['category']} Precio: {info['price']} Cantidad: {info['quantity']} \n")


def update_product(id, title = None, author = None, category = None ,price = None , quantity = None ): #This is to update values ​​by ID
    data = files()
    id = str(id)
    if id in data:
        if title:
            data[id]["title"] = title
        if author:
            data[id]["author"] = author
        if category:
            data[id]["category"] = category
        if price:
            data[id]["price"] = price
        if quantity:
            data[id]["quantity"] = quantity
        save(data)
        print("Producto actualizado.")
    else:
        print("Producto no encontrado.")

def deleteProduct(id): #This removes it by ID
    data = files()
    if id in data: 
        del data[id]
        save(data)
        print("Producto eliminado. ")
    else:
        print("no se encuentra el producto.")


def generar_id(data2): #This function is used to create a client ID
    next_id = max([int(k) for k in data2.keys()], default=0) + 1
    return str(next_id)


def register_purchase(id, client, quantity, date, discount): #This function is used to save using ID
    data2 = filesclient()
    data = files()
    found = False
    id = str(id)
    
    if id in data: #We are registering the sale with a new ID, ensuring that there is stock available.
        if quantity <= data[id]["quantity"]:
            new_id = generar_id(data2)
            author = data[id]['author']
            price = data[id]['price']
            total = quantity * price * (1 - discount)
            
            data2[new_id] = {
                "client": client,
                "author": author,
                "price": price,
                "quantity": quantity,
                "discount": discount,
                "total": total,
                "date": date
            }
            
            data[id]["quantity"] -= quantity
            
            save(data)  
            save2(data2)   
            print(f"Venta registrada con ID: {new_id}")
            found = True
        else:
            print("El stock es insuficiente")
    else:
        print("Producto no encontrado")
    
  
def read_sales(): #This function is for viewing sales and, if there are none, displaying a message.
    data2 = filesclient()
    if not data2:
        print("No hay ventas registradas.")

    for key, info in data2.items():
            print(f"\n {key}. cliente: {info['client']} - Autor: {info['author']} - Precio: {info['price']} - Cantidad: {info['quantity']} - Descuento: {info['discount']} - Fecha: {info['date']}")

def most_sales(): #It is used to count the total sales per author
    data2 = filesclient()
    sales_author = {}
    price = 0
    total_quantity = 0
    discount = 0
    for key, value in data2.items():
        price += value['price']
        total_quantity += value['quantity']
        discount += value['discount']
        author = value['author']
        sales_author[author] = sales_author.get(author, 0) + value['quantity']
    
    print("\n-----Ventas por autor-----\n")
    for author, total in sales_author.items():
        print(f"Autor: {author} - vendio: {total}")   
    print(f"Cantidad de ventas totales: {total_quantity}, Ganancia: {total_quantity * price - discount}")



def top(): #It is used to organize the items and highlight the best sellers.
    data2 = filesclient()
    product_sales = {}
    
    for key, value in data2.items():
        product = value['author']  
        product_sales[product] = product_sales.get(product, 0) + value['quantity']
    
    top3 = sorted(product_sales.items(), key=lambda x: x[1], reverse=True)[:3]
    
    print("\n-----Top 3 productos más vendidos-----\n")
    for i, (product, quantity) in enumerate(top3, 1):
        print(f"{i}. {product}: {quantity} unidades")