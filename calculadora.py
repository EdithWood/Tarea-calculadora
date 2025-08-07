print("--- Calculadora Básica ---")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")
print("5. Módulo")
print("6. Operación mixta")
print("--------------------------")

# Pedir al usuario que elija una opción numérica
opcion = int(input("Introduce el número de la operación que quieres realizar: "))

print("---")

# Usar una estructura condicional para ejecutar la operación elegida
if opcion == 1:
    num1 = float(input("Por favor, introduce el primer número: "))
    num2 = float(input("Por favor, introduce el segundo número: "))
    suma = num1 + num2
    print(f"El resultado de la suma es: {suma}")

elif opcion == 2:
    num1 = float(input("Por favor, introduce el primer número: "))
    num2 = float(input("Por favor, introduce el segundo número: "))
    resta = num1 - num2
    print(f"El resultado de la resta es: {resta}")

elif opcion == 3:
    num1 = float(input("Por favor, introduce el primer número: "))
    num2 = float(input("Por favor, introduce el segundo número: "))
    multiplicacion = num1 * num2
    print(f"El resultado de la multiplicación es: {multiplicacion}")

elif opcion == 4:
    num1 = float(input("Por favor, introduce el primer número: "))
    num2 = float(input("Por favor, introduce el segundo número: "))
    if num2 != 0:
        division = num1 / num2
        print(f"El resultado de la división es: {division}")
    else:
        print("Error: No se puede dividir entre cero.")

elif opcion == 5:
    num1 = float(input("Por favor, introduce el primer número: "))
    num2 = float(input("Por favor, introduce el segundo número: "))
    modulo = num1 % num2
    print(f"El resultado del módulo es: {modulo}")

elif opcion == 6:
    print("--- Calculadora de Expresiones ---")
    print("Introduce una expresión matemática con 3 o más números.")
    print("Puedes usar +, -, *, /")
    print("Ejemplo: 2 + 4 * 3")
    print("--------------------------")
    expresion = input("Introduce tu operación matemática: ")

    try:
        resultado = eval(expresion)
        print(f"\nEl resultado de la operación es: {resultado}")
    except Exception:
        print("\nError: La expresión ingresada no es válida.")

else:
    # Este bloque se ejecuta si la opción NO es 1, 2, 3, 4, 5 o 6.
    print("Error: La opción no está disponible. Por favor, elige un número del 1 al 6.")

print("---")