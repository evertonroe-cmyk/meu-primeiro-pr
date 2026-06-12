def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        raise ValueError("Nao e possivel dividir por zero")
    return a / b

if __name__ == "__main__":
    a = float(input("Digite o primeiro numero: "))
    op = input("Digite o operador (+, -, *, /): ")
    b = float(input("Digite o segundo numero: "))

    if op == "+":
        print(f"Resultado: {soma(a, b)}")
    elif op == "-":
        print(f"Resultado: {subtracao(a, b)}")
    elif op == "*":
        print(f"Resultado: {multiplicacao(a, b)}")
    elif op == "/":
        print(f"Resultado: {divisao(a, b)}")
    else:
        print("Operador invalido")
