# EJ8BISQ

cantidad = float(input ("¿cantidad a invertir? "))
interes = float(input("¿interes porcentual anual? "))
años = int(input("¿años?"))
print("capital final: " + str(round(cantidad * (interes / 100 + 1)** años,2)))