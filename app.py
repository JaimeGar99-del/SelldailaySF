#software para las ventas diarias
#solicitamos la siguiente informacion del cliente

while True:
    try:
        nuevafactura = input("Desea realizar una factura? si / no: ").lower()

        if nuevafactura == "si":

            print("--------------------")
            print("|Nombre del cliente|")
            print("--------------------")

            # VALIDACIÓN NOMBRE (solo letras y espacios)
            while True:
                client_name = input("Ingresar nombre del cliente: ").strip()
                if client_name.replace(" ", "").isalpha() and client_name != "":
                    break
                else:
                    print("Nombre no válido. no has escrito algo valido solo se permiten letras.")

            print("---------------------")
            print("|Precio del Producto|")
            print("---------------------")

            # VALIDACIÓN PRECIO
            while True:
                entrada_valor = input("Ingresar valor del producto: ")

                # Eliminar puntos de miles
                entrada_valor = entrada_valor.replace(".", "").replace(",", "")

                if entrada_valor.isdigit():
                    producto_valor = float(entrada_valor)
                    if producto_valor > 0:
                        break
                    else:
                        print("Valor no válido. Debe ser mayor que 0.")
                else:
                    print("Error: debes ingresar solo números.")

            print("El valor unitario de tu producto es: {}".format(producto_valor))

            print("----------------------")
            print("|Cantidad de Producto|")
            print("----------------------")

            # VALIDACIÓN CANTIDAD
            while True:
                entrada_cantidad = input("Ingresar cantidad del producto: ")

                if entrada_cantidad.isdigit():
                    producto_cantidad = int(entrada_cantidad)
                    if producto_cantidad > 0:
                        break
                    else:
                        print("Valor no válido. Debe ser mayor que 0.")
                else:
                    print("Error: debes ingresar solo números enteros.")

            print("La cantidad de unidades de tu producto es: {}".format(producto_cantidad))

            print("----------------------")
            print("|    Membresia vip   |")
            print("----------------------")

            # VALIDACIÓN MEMBRESÍA
            while True:
                membresia = input("Tiene membresia vip si / no: ").lower()
                if membresia == "si":
                    valordescuento = (producto_valor * producto_cantidad) * 0.10
                    break
                elif membresia == "no":
                    valordescuento = 0
                    break
                else:
                    print("Valor no permitido, por favor ingresa si / no.")

            subtotal = producto_valor * producto_cantidad
            valortotal = subtotal - valordescuento

            print("---------------------------------------")
            print("|El nombre del cliente es: {}|".format(client_name))
            print("|EL subtotal de la compra es: {:.1f}|".format(subtotal))
            print("|EL valor de descuento aplicado es {:.1f}|" .format(valordescuento))
            print("|EL total a pagar es {:.1f}|".format(valortotal))
            print("---------------------------------------")

        elif nuevafactura == "no":
            print("--------------------")
            print("|Muchas gracias, nos vemos la proxima|")
            print("--------------------")
            break

        else:
            print("Valor no permitido, por favor ingresa si / no.")

    except ValueError:
        print("Error: debes ingresar un número válido.")