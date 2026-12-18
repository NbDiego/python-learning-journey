# Variável é um nome que referencia um valor

# Conceitos importantes:
# - Armazenamento
# - Atribuição
# - Acesso
# - Reutilização
# - Atualização

# Exercicio:
# Uma empresa possui um projeto chamado Migração de Dados.
# Inicialmente, o responsável pelo projeto é João.
# Em determinado momento, precisamos guardar quem era o responsável anterior.
# Depois disso, a responsabilidade pelo projeto passa para Carlos.
# Ao final, o programa deve conseguir mostrar:

# Projeto: Migração de Dados
# Responsável atual: Carlos
# Responsável anterior: João

# Regras
# resolva utilizando somente 3 variáveis.
# Você não pode atribuir "João" diretamente à variável que representa o responsável anterior.
# Você precisará descobrir como fazer essa variável receber João utilizando outra variável que já contém esse valor.

# Nome do projeto
projeto = 'Migração de Dados'

# Nome do responsável atual
print()
responsavel_atual = input('Digite o nome do responsável pelo projeto: ')

# Nome do responsável anterior
responsavel_anterior = responsavel_atual

# Mostrar valores da atualização
print()
print(f'Responsável anterior...: {responsavel_anterior}')
print(f'Responsável atual......: {responsavel_atual}')
print()

# Atualização do responsável atual
responsavel_atual = input('Digite o nome do novo responsável pelo projeto: ')

# Apresentação dos resultados
print()
print(f'Projeto................: {projeto}')
print(f'Responsável anterior...: {responsavel_anterior}')
print(f'Responsável atual......: {responsavel_atual}')
print()
