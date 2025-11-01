


def mostrar_menu():
    print(" ELEIÇÃO SENAI 2025 ")
    print("1 - Candidato A")
    print("2 - Candidato B")
    print("3 - Candidato C")
    print("0 - Encerrar votação")

def contar_votos(votos):
    print("\nRESULTADO FINAL")
    print(f"Candidato A: {votos[0]} voto(s)")
    print(f"Candidato B: {votos[1]} voto(s)")
    print(f"Candidato C: {votos[2]} voto(s)")

    vencedor = votos.index(max(votos))
    if vencedor == 0:
        print("Vencedor: Candidato A 🏆")
    elif vencedor == 1:
        print("Vencedor: Candidato B 🏆")
    else:
        print("Vencedor: Candidato C 🏆")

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
