# Variável é um nome que referencia um valor

# Conceitos importantes:
# - Armazenamento
# - Atribuição
# - Acesso
# - Reutilização
# - Atualização

# Exercicio:
# # Uma empresa possui 120 licenças de software disponíveis.
# Durante o mês aconteceram estas movimentações:
# - 35 licenças foram utilizadas por funcionários;
# - a empresa comprou mais 50 licenças;
# - depois, outras 20 licenças foram utilizadas.
# No final do mês, a empresa quer saber quantas licenças ainda estão disponíveis.

# Armazenamento produto
produto = 'Licenças de software'

# Inicializar váriavel de licenças disponíveis
licenças_software = 120

# Novas linceças de software
novas_licencas_software = 50

# Licenças de software utilizadas
utilizacao_licenca_software = 35

# 1º Movimentação
licenças_software = licenças_software - utilizacao_licenca_software

# 2º Movimentação
licenças_software = licenças_software + novas_licencas_software

# Licenças de software utilizadas
utilizacao_licenca_software = 20

# 3º Movimentação
licenças_software = licenças_software - utilizacao_licenca_software

# Mostrar Resultado
print()
print(f'Temos {licenças_software} de {produto} no momento.')
print()
