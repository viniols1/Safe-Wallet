import banco_dados


def exibir_menu():
    print("\n--- SAFE-WALLET: SEU GERENCIADOR FINANCEIRO ---")
    print("1. Adicionar Novo Gasto ou Ganho")
    print("2. Ver Extrato (Listar Tudo)")
    print("3. Ver Saldo Atual")
    print("4. Remover um Registro (pelo ID)")
    print("5. Sair do Sistema")
    print("-----------------------------------------------")


def iniciar_sistema():
    banco_dados.criar_banco()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1, 2, 3, 4 ou 5): ")

        if opcao == "1":
            print("\n--- REGISTRANDO NOVA TRANSAÇÃO ---")
            descricao = input("Descrição: ")
            valor = float(
                input("Valor (ex: 1000.00 p/ ganho ou -50.00 p/ gasto): "))
            categoria = input("Categoria: ")

            data_br = input("Data (formato: DD/MM/AAAA): ")

            dia, mes, ano = data_br.split('/')
            data_banco = f"{ano}-{mes}-{dia}"

            banco_dados.adicionar_transacao(
                descricao, valor, categoria, data_banco)

        elif opcao == "2":
            print("\n--- EXTRATO FINANCEIRO ---")
            registros = banco_dados.listar_transacoes()
            if not registros:
                print("Nenhum registro encontrado.")
            else:
                for item in registros:
                    ano, mes, dia = item[4].split('-')
                    data_exibicao = f"{dia}/{mes}/{ano}"

                    print(
                        f"ID: {item[0]} | {item[1]} | R$ {item[2]} | Cat: {item[3]} | Data: {data_exibicao}")

        elif opcao == "3":
            total = banco_dados.calcular_saldo()
            print(f"\nSALDO TOTAL ATUAL: R$ {total:.2f}")

        elif opcao == "4":
            print("\n--- REMOVENDO REGISTRO ---")
            registros = banco_dados.listar_transacoes()
            if not registros:
                print("Não há nada para remover.")
            else:
                for item in registros:
                    print(f"ID: {item[0]} | {item[1]} | R$ {item[2]}")

                id_para_remover = int(
                    input("\nDigite o ID do registro que deseja apagar: "))
                banco_dados.remover_transacao(id_para_remover)

        elif opcao == "5":
            print("Saindo do Safe-Wallet... Até logo!")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    iniciar_sistema()
