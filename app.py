#software para las ventas diarias
#solicitamos la siguiente informacion del cliente

while True:
    try:
        nuevafactura = input("Desea realizar una factura? si / no: ").lower()
        if nuevafactura == "si":
        
            print("--------------------")
            print("|Nombre del cliente|")
            print("--------------------")
            client_name = input("Ingresar nombre del cliente: ")

            print("---------------------")
            print("|Precio del Producto|")
            print("---------------------")

            #  VALIDACIÓN PRECIO
            while True:
                producto_valor = float(input("Ingresar valor del producto: "))
                if producto_valor > 0:
                    break
                else:
                    print("Valor no válido. Debe ser mayor que 0.")
                    continue
            print("El valor unitario de tu producto es: {}".format(producto_valor))

            print("----------------------")
            print("|Cantidad de Producto|")
            print("----------------------")

            # 🔹 VALIDACIÓN CANTIDAD
            while True:
                producto_cantidad = int(input("Ingresar cantidad del producto: "))
                if producto_cantidad > 0:
                    break
                else:
                    print("Valor no válido. Debe ser mayor que 0.")

            print("La cantidad de unidades de tu producto es: {}".format(producto_cantidad))
                    
            print("----------------------")
            print("|    Membresia vip   |")
            print("----------------------")

            membresia = input("Tiene membresia vip si / no: ").lower()
            subtotal = producto_valor * producto_cantidad

            if membresia == "si":
                valordescuento = subtotal * 0.10
                valortotal = subtotal - valordescuento
            else:
                valordescuento = 0
                valortotal = subtotal

            print("---------------------------------------")
            print("|El nombre del cliente es: {}|".format(client_name))
            print("|EL subtotal de la compra es: {}|".format(subtotal))
            print("|EL valor de descuento aplicado es {}|".format(valordescuento))
            print("|EL total a pagar es {}|".format(valortotal))
            print("---------------------------------------")

        else:
            print("--------------------")
            print("|Muchas gracias, nos vemos la proxima|")
            print("--------------------")
            break

    except ValueError:
        print("Error: debes ingresar un número válido.")