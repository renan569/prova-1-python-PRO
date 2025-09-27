print("=== GERENCIAMENTO DE COMPRAS ===")

total_gasto = 0
qtd_maior_1000 = 0
produto_mais_barato = ""
preco_mais_barato = None

while True:
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto (R$): "))

    # somar ao total
    total_gasto += preco

    # contar se maior que 1000
    if preco > 1000:
        qtd_maior_1000 += 1

    # verificar mais barato
    if preco_mais_barato is None or preco < preco_mais_barato:
        preco_mais_barato = preco
        produto_mais_barato = nome

    # continuar?
    continuar = input("Deseja adicionar mais produtos? [S/N]: ").strip().upper()
    if continuar == "N":
        break

# --- Resumo ---
print("\n=== RESUMO DA COMPRA ===")
print(f"Total gasto: R$ {total_gasto:.2f}")
print(f"Quantidade de produtos acima de R$1000: {qtd_maior_1000}")
print(f"Produto mais barato: {produto_mais_barato} (R$ {preco_mais_barato:.2f})")
