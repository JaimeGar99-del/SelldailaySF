#software para las ventas diarias
#solicitamos la siguiente informacion del cliente

from ast import Break


print("--------------------")
print("|Nombre del cliente|")
print("--------------------")
client_name = input("Ingresar nombre del cliente: ")

print("---------------------")
print("|Precio del Producto|")
print("---------------------")
try:
    producto_valor = float(input("Ingresar valor del producto: "))
    if producto_valor <=0:
        print("valor no valido")
    elif producto_valor > 0:
        print("----------------------")
        print("|Cantidad de Producto|")
        print("----------------------")
    producto_cantidad = int(input("Ingresar cantidad del producto: "))
    if producto_cantidad <=0:
        print("valor no valido")
    elif producto_cantidad > 0:
        print("----------------------")
        print("|    Membresia vip   |")
        print("----------------------")

    membresia = input("tiene membresia vip si, no: ").lower()
    subtotal = producto_valor * producto_cantidad


    if membresia == "si":
        valordescuento = subtotal * 0.10
        valortotal = subtotal - valordescuento
        print("---------------------------------------")
        print("|El nombre del cliente es: {}         |".format(client_name))
        print("|EL subtotal de la compra es: {}      |".format(subtotal))
        print("|EL valor de descuento aplicado es {} |".format(valordescuento))
        print("|EL total como pago final es {}       |".format(valortotal))
        print("---------------------------------------")
    else:
        print("---------------------------------------")
        print("|El nombre del cliente es: {}         |".format(client_name))
        print("|EL subtotal de la compra es: {}      |".format(subtotal))
        print("|EL valor de descuento aplicado es 0  |")
        print("|EL total a pagar es {}               |".format(subtotal))
        print("---------------------------------------") 
        print("obten nuestra membresia y lleva un 10 porciento de descuento en todo lo que compres")
except ValueError:
    print("sytem error")       