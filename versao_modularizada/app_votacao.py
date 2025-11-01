from funcoes_votacao import mostrar_menu, contar_votos

def main():
    votos = [0, 0, 0]
    while True:
        mostrar_menu()
        opcao = int(input("Digite o número do seu voto: "))

        if opcao == 0:
            break
        elif opcao in [1, 2, 3]:
            votos[opcao - 1] += 1
        else:
            print("Opção inválida!")

    contar_votos(votos)

if __name__ == "__main__":
    main()
