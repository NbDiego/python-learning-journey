# Variável é um nome que referencia um valor

# Conceitos importantes:
# - Armazenamento
# - Atribuição
# - Acesso
# - Reutilização
# - Atualização

# Exercicio:
# Uma loja possui um Monitor.
# O preço inicial do monitor é R$ 1.200.
# A loja decidiu aumentar o preço em R$ 150.
# Seu programa deve guardar:
# - o nome do produto;
# - o preço inicial;
# - o valor do aumento;
# - o novo preço após o aumento.
# No final, mostre uma mensagem semelhante a:
# O Monitor custava R$ 1200 e agora custa R$ 1350.
# Regra
# Quero que o novo preço seja calculado utilizando as variáveis que você criou. 
# Não coloque 1350 diretamente no resultado.

# Armazenar o produto
produto = 'Monitor'

# Valor inicial
preco_original = 1200

# Reajuste de valor
aumento_preco = 150

# Valor final
valor_de_venda = preco_original + aumento_preco

# Mostrar mensagem
print()
print(f'O {produto} custava R$ {preco_original} e agora custa R$ {valor_de_venda}')
print()
