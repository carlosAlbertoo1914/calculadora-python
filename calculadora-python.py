print("=== calculadora ===")

numero1 = float(input("digite o primeiro numero: "))
numero2 = float(input("digite o segundo numero: "))

print("escolha a operacao:")
print("+ - soma")
print("- - subtraçao")
print("* - multplicação")
print("/ - divisão")

operacao = input("digite a operacao: ")

if operacao == "+":
    resultado = numero1 + numero2
    print("resultado:", resultado)

elif operacao == "-":
    resultado = numero1 - numero2
    print("resultado:", resultado)

elif operacao == "*":
    resultado = numero1 * numero2
    print("resultado:", resultado)

elif operacao == "/":
     if numero2 != 0:
         resultado = numero1 / numero2
         print("resultado:", resultado)
     else:
             print("não é possivel dividir por zero!")

else:
    print("operacao inválida")
