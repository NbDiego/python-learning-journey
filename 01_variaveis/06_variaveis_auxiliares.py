# Variável é um nome que referencia um valor

# Conceitos importantes:
# - Armazenamento
# - Atribuição
# - Acesso
# - Reutilização
# - Atualização

# Exercicio:
# Uma empresa possui dois funcionários responsáveis por projetos:
# Carlos é responsável pelo projeto A.
# João é responsável pelo projeto B.
# Por uma reorganização, eles vão trocar os projetos entre si.
# No início:
# Projeto A: Carlos
# Projeto B: João
# Depois da troca, o programa precisa mostrar:
# Projeto A: João
# Projeto B: Carlos
# Regra importante
# Você deve começar com apenas estas duas variáveis:
# responsavel_projeto_a = 'Carlos'
# responsavel_projeto_b = 'João'
# Depois disso, você pode criar somente mais uma variável auxiliar.
# Não pode escrever 'Carlos' ou 'João' novamente para realizar a troca. 
# Você precisa conseguir fazer a troca usando os valores que já estão armazenados nas variáveis.

# Inicio do Projeto
responsavel_projeto_a = 'Carlos'
responsavel_projeto_b = 'João'

# Mostrar estado inicial
print()
print(f'Projeto A: {responsavel_projeto_a}')
print(f'Projeto B: {responsavel_projeto_b}')

# Variável auxiliar
responsavel_temporario = responsavel_projeto_b

# Troca de responsável
responsavel_projeto_b = responsavel_projeto_a
responsavel_projeto_a = responsavel_temporario

# Mostrar resultado
print()
print(f'Projeto A: {responsavel_projeto_a}')
print(f'Projeto B: {responsavel_projeto_b}')
print()
