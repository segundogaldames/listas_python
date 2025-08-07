class Producto:
    def __init__(self, producto, precio):
        self.nombre = producto
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} - ${self.precio:.0f}"
    
class CarritoCompras:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto agregado {producto}")

    def eliminar_producto(self, nom_producto):
        for producto in self.productos:
            if producto.nombre.lower() == nom_producto.lower():
                self.productos.remove(producto)
                print(f"Producto eliminado {nom_producto}")
                return   
                    
        print("Producto no encontrado")

    def mostrar_productos(self):
        if self.productos:
            for producto in self.productos:
                print(f" - {producto}")
            
            return
        
        print("El carrito está vacío")

    def total(self):
        return sum(producto.precio for producto in self.productos)
    
def menu():
    print("*************")
    print("Menú de Opciones")
    print("1. Agregar Producto")
    print("2. Eliminar Producto")
    print("3. Ver Productos")
    print("4. Total a Pagar")
    print("5. Salir")

#programa principal
if __name__ == "__main__":
    carrito = CarritoCompras()

    estado = True
    while estado:
        menu()
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion == 1:
                nombre = input("Ingrese el nombre del producto: ")
                try:
                    precio = int(input("Ingrese el precio del producto: "))
                    producto = Producto(nombre,precio)
                    carrito.agregar_producto(producto)
                except ValueError:
                    print("Ingrese un precio válido")
            elif opcion == 2:
                nombre = input("Ingrese el nombre del producto que desea eliminar: ")
                carrito.eliminar_producto(nombre)
            elif opcion == 3:
                carrito.mostrar_productos()
            elif opcion == 4:
                print(f"Total a pagar: ${carrito.total()}")
            elif opcion == 5:
                print("Muchas gracias por usar nuestra App")
                estado = False
            else:
                print("Ingrese una opción válida")

        except ValueError:
            print("Opción incorrecta")
    