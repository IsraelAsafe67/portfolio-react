from math import log10

def menu():
    while True:
        print("calculadora de escalas logaritmicas")
        print("selecione uma opção abaixo: \n" \
        "1 - Escala pH \n" \
        "2 - Escala Richter \n" \
        "3 - Sair")
        opcao = int(input("Escolha: ")) 

        if opcao == 1:
            ph()
        elif opcao == 2:
                Richter()
        elif opcao == 3:
            print("ate logo!")
            break
        else:
            print("opção invalida")

def ph():
    print("Escala de pH")
    print("-------------")
    while True:
        print("para sair do programa, digite 0")
        h3o = float(input("Digite a quantidade de H3o/mol na substância: "))

        if h3o == 0:
           print("Saindo")
           break
                                
        else:
           ph = -1 * log10(h3o)

        if ph > 0 and ph < 7:
            print(f'O ph de {ph: .2f} é considerado ácido')
        elif ph < 7 and ph <= 14:
            print (f'O ph de {ph: .2f} é considerado alcalino')
        elif ph == 7:
            print(f'O ph de 7 é considerado neutro')
        else:
            print("O ph não pode ser calculado")

def Richter():
    print("escala richiter")
    print("---------------")

    while True:
        print('Selecione uma opção abaixo: \n' \
        "1 - Joules para magnetude \n" \
        "2 - magnetude para joules \n"\
        "3 - voltar ao menu principal")
        opcao = int(input("opção escolhida: "))

        if opcao == 1:
            joules = float(input("digite a quantidade de energia(joules): "))
            if joules <= 0:
                print("quantidade de energia inválida")
            else:
                res = (log10(joules) - 4.8) / 1.5
                print(f'A magnitude do terrenoto é de {res: .2f} na escala Richter')
        elif opcao == 2:
                magnetude = float(input("Digite a magnetude do terremoto: "))
                if magnetude <= 0:
                    print("Magnetude inválida!") 
                else:
                    res = 10 ** (1.5 * magnetude + 4.8)
                    print(f'A magnetude equivale a {res: .2f} Joules de energia')
        elif opcao == 3:
            break


menu()