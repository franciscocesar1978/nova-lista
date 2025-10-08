import json
import os

# Arquivo para salvar a lista
ARQUIVO = "lista_compras.json"

# Carregar lista existente
def carregar_lista():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# Salvar lista
def salvar_lista(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)

# Mostrar lista formatada
def mostrar_lista(lista):
    if not lista:
        print("\n📭 Sua lista está vazia.\n")
        return

    print("\n📋 Lista de Compras:")
    print("=" * 50)
    total = 0
    for i, item in enumerate(lista, 1):
        subtotal = item['quantidade'] * item['preco']
        total += subtotal
        print(f"{i}. {item['produto']} | Qtd: {item['quantidade']} | "
              f"Preço: R$ {item['preco']:.2f} | Subtotal: R$ {subtotal:.2f}")
    print("=" * 50)
    print(f"💰 Total: R$ {total:.2f}\n")

# Programa principal
def main():
    lista = carregar_lista()

    while True:
        print("=== MENU ===")
        print("1 - Adicionar item")
        print("2 - Remover item")
        print("3 - Ver lista")
        print("4 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            produto = input("Nome do produto: ").strip()
            if not produto:
                print("⚠ Nome inválido!")
                continue
            try:
                quantidade = int(input("Quantidade: "))
                preco = float(input("Preço unitário (R$): "))
            except ValueError:
                print("⚠ Valores inválidos!")
                continue

            lista.append({"produto": produto, "quantidade": quantidade, "preco": preco})
            salvar_lista(lista)
            print("✅ Item adicionado com sucesso!\n")

        elif opcao == "2":
            mostrar_lista(lista)
            try:
                idx = int(input("Número do item para remover: ")) - 1
                if 0 <= idx < len(lista):
                    removido = lista.pop(idx)
                    salvar_lista(lista)
                    print(f"🗑 Item '{removido['produto']}' removido!\n")
                else:
                    print("⚠ Número inválido!\n")
            except ValueError:
                print("⚠ Entrada inválida!\n")

        elif opcao == "3":
            mostrar_lista(lista)

        elif opcao == "4":
            print("👋 Saindo... até logo!")
            break

        else:
            print("⚠ Opção inválida!\n")

if __name__ == "__main__":
    main()


