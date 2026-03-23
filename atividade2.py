n1 = int(input("Entre com o primeiro numero: "))
n2 = int(input("Entre com o segundo numero: "))
if n1 > n2:
    print("O maior numero é: ", n1)
else:
    print("O maior numero é: ", n2)


n1 = int(input("Digite um número inteiro: "))
if n1 % 2 == 0:
    print("O número é par")
else:
    print("O número é ímpar")





    estado_civil = input("Digite seu estado civil (s, c, d, vi): ").lower()
if estado_civil == 's':
    print("Solteiro(a)")
elif estado_civil == 'c':
    print("Casado(a)")
elif estado_civil == 'd':
    print("Divorciado(a)")
elif estado_civil == 'vi':
    print("Viúvo(a)")
else:
    print("Estado civil inválido")