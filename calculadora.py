print('Calculadora Simples Python')

print('Escolha a opção desejada: ')
print('[1] Adição')
print('[2] Subtração')
print('[3] Multiplicação')
print('[4] Divisão')
opcao = int(input())

numero1 = int (input('Digite o primeiro número: '))
numero2 = int (input('Digite o segundo número: '))

if opcao == 1:
    print(f'Resultado da soma: {numero1 + numero2}')
elif opcao  == 2:
    print(f'Resultado da subtração: {numero1 - numero2}')
elif opcao  == 3:
    print(f'Resultado da multiplicação: {numero1 * numero2}')
elif opcao  == 4:
    print(f'Resultado da divisão: {numero1 / numero2}')