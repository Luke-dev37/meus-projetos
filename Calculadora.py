from time import sleep

print(40*"=")
print("bem vindo ao meu primeiro projeto")
print(40*"=")

nome = input("qual é o seu nome? ")
print("iniciando calculadora...")
sleep(3)

print(f"Calculadora iniciada! E ai {nome} bora começar?")

continua = "s"
while continua == "s":
    num1 = float(input("digite o primeiro numero: "))
    op = input("digite a operação (+,-,*,/): ")
    num2 = float(input("digite o segundo numero: "))

    if(op =="+"):
        resultado = num1 + num2
    elif(op =="-"):
        resultado = num1 - num2
    elif(op =="*"):
        resultado = num1 * num2
    elif(op =="/"):
        resultado = num1 / num2
    else:
        resultado = 0

    print(f"Resultado: {resultado}")

    continua = input("deseja continuar? (S/N): ")