# EJ11BISQ

barras = int(input("introduce el numero de filas vendidas que no son frescas: "))
precio = 3.49
descuento = 0.6
coste = barras * precio * (1 - descuento)
print ("el coste de una fila fresca es " + str(precio) + "Q")
print ("el descuento sobre una fila no fresca es " + str(descuento * 100) + "%")
print ("el coste final a pagar es " + str(round(coste, 2 )) + "Q")