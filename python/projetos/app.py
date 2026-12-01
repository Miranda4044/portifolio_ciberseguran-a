import os

print('Sabor Express\n')

 #O print é utilizado para expor algo na tela do usuário e o \n é utilizado para pular uma linha


print('1 Cadastrar Restaurante')
print('2 Listar Restaurantes')
print('3 Ativar Restaurante')
print('4 Sair\n')

opçao_escolhida = int (input('Escolha uma opção: '))

#a 'opçao_escolhida' é uma variável que armazena a opção escolhida pelo usuário, e o input() é utilizado para receber a entrada do usuário.
#a f-string é utilizada para formatar a string e exibir a opção escolhida pelo usuário.

def finalizar_app():
    os.system('cls')
    print('Finalizando o aplicativo...\n')

    #O def é utilizado para definir uma função, e a função finalizar_app() é utilizada para finalizar o aplicativo.
    #o os.system('cls') é utilizado para limpar a tela do terminal, porem ela tem que ser importada no inicio do código de uma biblioteca chamada os, que é utilizada para interagir com o sistema operacional.


if opçao_escolhida == 1:
    print('\nCadastrar Restaurante')
elif opçao_escolhida == 2:
    print('\nListar Restaurantes')
elif opçao_escolhida == 3:
    print('\nAtivar Restaurante')
else:
    finalizar_app()



#O if é utilizado para verificar a condição da variável 'opçao_escolhida' e executar o bloco de código correspondente à opção escolhida pelo usuário.
#Já o elif é utilizado para verificar outras condições caso a primeira não seja satisfeita, e o else é utilizado para executar um bloco de código caso nenhuma das condições anteriores seja satisfeita.
#O == é utilizado para comparar a variável 'opçao_escolhida' com o valor da opção escolhida pelo usuário.
#Mas, o input() retorna uma string, então é necessário converter a variável 'opçao_escolhida' para inteiro utilizando a função int() para que a comparação seja feita corretamente. 
