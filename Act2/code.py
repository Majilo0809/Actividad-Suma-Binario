# Compuerta AND: devuelve 1 solo si ambos valores son 1
def AND(a, b):
    return a & b

# Compuerta OR: devuelve 1 si al menos uno de los valores es 1
def OR(a, b):
    return a | b

# Compuerta NOT: invierte el valor (0 -> 1, 1 -> 0)
def NOT(a):
    return 1 - a

# XOR USANDO AND, OR, NOT
#------------------------------
# XOR: devuelve 1 si los valores son diferentes
def XOR(a, b):
    return OR(AND(a, NOT(b)), AND(NOT(a), b))


# Realiza la suma de 3 bits (a, b y acarreo de entrada)
# Retorna: suma y acarreo de salida
def full_adder(a, b, cin):
    s1 = XOR(a, b)           # Primer XOR entre a y b
    suma = XOR(s1, cin)      # Segundo XOR con acarreo de entrada

    c1 = AND(a, b)           # Acarreo si a y b son ambos 1
    c2 = AND(s1, cin)        # Acarreo si s1 y cin son ambos 1
    cout = OR(c1, c2)        # Acarreo de salida

    return suma, cout


# Realiza suma o resta de dos numeros de 4 bits
# modo = 0 -> suma
# modo = 1 -> resta (usa complemento a dos)
def sumador_restador_4bits(A, B, modo):
    resultado = [0, 0, 0, 0]  # Array para guardar resultado
    carry = modo               # Acarreo inicial (1 para resta, 0 para suma)

    # Procesa cada bit de derecha a izquierda
    for i in range(4):
        b_mod = XOR(B[i], modo)  # Invierte los bits de B si es resta (modo=1)
        resultado[i], carry = full_adder(A[i], b_mod, carry)

    return resultado, carry


# Ejecucion de ejemplo
# A = 5 (0101), B = 3 (0011) - bit menos significativo primero
A = [1, 0, 1, 0]  # 5 en binario (LSB primero)
B = [1, 1, 0, 0]  # 3 en binario (LSB primero)

# Suma: 5 + 3 = 8 (1000)
resultado_suma, carry_suma = sumador_restador_4bits(A, B, 0)
print("Suma (5 + 3):", resultado_suma, "Carry:", carry_suma)

# Resta: 5 - 3 = 2 (0010)
resultado_resta, carry_resta = sumador_restador_4bits(A, B, 1)
print("Resta (5 - 3):", resultado_resta, "Carry:", carry_resta)
