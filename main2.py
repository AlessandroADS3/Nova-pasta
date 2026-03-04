class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def calcular_valor_total(self):
    #Retorna a multiplicao do preco pela quantidade
        return self.preco * self.quantidade
    
    def __str__(self):
        #Retorna uma string formatada com os dados do produto
        return f"Produto: {self.nome} | Preco: R$ {self.preco:.2f} | Estoque: {self.quantidade}"
    
    # --- Programa Principal ---
    print("=== Cadastro de Produto ===")

    #Entrada de dados
    nome_input = input("Nome do produto: ")
    preco_input = float(input("Preco: R$ "))
    quantidade_input = int(input("Quantidade em estoque: "))

    #Instanciando o objeto
    meu_produto = Produto(nome_input, preco_input, quantidade_input)

    print("\n--- Resumo do Cadastro ---")

    #Imprimindo o objeto
    print(meu_produto)

    #Calculando e imprimindo o valor total em estoque
    valor_total = meu_produto.cacular_valor_valor_total()
    print(f"Valor total em estoque: R$ {valor_total:.2f}")