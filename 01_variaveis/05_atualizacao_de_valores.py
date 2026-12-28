# Variável é um nome que referencia um valor

# Conceitos importantes:
# - Armazenamento
# - Atribuição
# - Acesso
# - Reutilização
# - Atualização

# Exercicio:
# Uma pessoa possui R$ 2.000 em sua conta bancária.
# Durante o dia acontecem três movimentações, nesta ordem:
# 1. Ela recebe um depósito de R$ 500.
# 2. Depois paga uma conta de R$ 300.
# 3. Depois faz uma compra de R$ 250.
# Crie as variáveis que considerar necessárias e atualize o saldo conforme cada movimentação acontece.
# No final, mostre:
# Saldo final: R$ 1950
# Regra adicional: Mantenha uma única variável representando o saldo da conta durante as movimentações.

# Saldo inicial da conta
saldo_cc = 2000

# Valor do depósito
deposito = 500

# Pagamento
pgto_cta = 300

# Compra realizada
compra = 250

# 1º Movimentação bancaria
saldo_cc = saldo_cc + deposito

# 2º Movimentação bancaria
saldo_cc = saldo_cc - pgto_cta

# 3º Movimentação bancaria
saldo_cc = saldo_cc - compra

# Mostrar saldo bancario
print()
print(f'Saldo Final: R$ {saldo_cc}')
print()
