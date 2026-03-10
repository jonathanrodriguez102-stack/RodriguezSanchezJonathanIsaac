# Calculadora a IMC
peso = 68 #kg
altura = 1.62 #metros

imc = peso / (altura ** 2)
print(f"tu IMC es: {imc:2f}")

if imc < 18.5:
    print("bajo de baso")

elif imc > 30:
    print("peso normal")

else:
 print("obesidad")