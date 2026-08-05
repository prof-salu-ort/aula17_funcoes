# FUNÇÃO, MÉTODO ou PROCEDIMENTO
# É um bloco de código que podemos definir e depois reaproveitá-lo em partes do programa.

    #Vantagens
        #REAPROVEITAMENTO DE CÓDIGO
        #MANUTENÇÃO (dividir pra conquistar)
        #ORGANIZAÇÃO
        #ABSTRAÇÃO

#ESTRUTURA DE UMA FUNÇÃO
##############################################
def nome_da_funcao(parametros):
   # codigo que sera implementado pela função
   pass
##############################################

#Declarando uma função (criação)
def minha_saudacao_01():
   print('Bem-vindo aluno.')
   print('Hoje teremos aula de python.')
   print()

# Chamada de Função (call)
minha_saudacao_01()

#PARÂMETROS DE UMA FUNÇÃO
def minha_saudacao_02(nome_aluno):
   print(f'Bem-vindo {nome_aluno}.')
   print('Hoje teremos aula de python.')
   print()

minha_saudacao_02('Juca')
minha_saudacao_02('Ana')

def minha_saudacao_03(nome_aluno, nome_disciplina):
   print(f'Bem-vindo {nome_aluno}.')
   print(f'Hoje teremos aula de {nome_disciplina}.')
   print()

minha_saudacao_03('Juca', 'python')
minha_saudacao_03('Ana', 'Postgres')
minha_saudacao_03('HTML5, CSS e JS', 'Mariano') #ERRO, valores trocados
minha_saudacao_03(nome_disciplina='HTML5, CSS e JS', nome_aluno='Mariano')

#Parâmetros com Valores Padrão (Default)
    #Os parâmetro default, SEMPRE devem ser os ultimos da lista de parâmetros
def minha_saudacao_04(nome_aluno, nome_disciplina, data='05/08/2026'):
   print(f'Bem-vindo {nome_aluno}.')
   print(f'Hoje ({data}) teremos aula de {nome_disciplina}.')
   print()

minha_saudacao_04('Angelina', 'Arquitetura de computadores')
minha_saudacao_04('Flavia', 'Java', '06/07/2026')

######################################################################
#Exercícios
# Criar 4 funções que calculam as operações basicas matematicas. 
#Cada função recebe 2 paramentos e imprime o resultado.
    #somar
    #subtrair
    #dividir
    #multiplicar

def somar(x, y):
   print(f'Somar: {x+y}')

def subtrair(x, y):
   print(f'Subtrair: {x-y}')

def multiplicar(x, y):
   print(f'Multiplicar: {x*y}')

def dividir(x, y):
   print(f'Dividir: {x/y}')

somar(7, 4)
subtrair(7, 4)
multiplicar(7, 4)
dividir(7, 4)
######################################################################

#ESCOPO DE VARIAVEIS
    #GLOBAIS --> Podem ser acessados de qualquer lugar do código
    #LOCAIS --> Podem ser acessadas APENAS dentro do bloco (função) onde foi criado

#VARIAVEL GLOBAL
disciplina_global = 'Técnicas de Programação I'

def imprime_horario(horario):
   #VARIAVEL LOCAL
   disciplina_local = 'Banco de Dados'
   print(f'Disciplina: {disciplina_global} as {horario}')
   print(f'Disciplina: {disciplina_local} as {horario}')


imprime_horario('17:00')
#print(f'Disciplina: {disciplina_local}') #erro

#Alterando variaveis globais dentro de uma função (NÃO RECOMENDADO)
variavel_global = 'Juca'

def imprime_nome():
   global variavel_global
   variavel_global = 'Marcio Canutto'
   print(variavel_global)

imprime_nome()

#Funções com retorno
def calcular_poder_ataque(forca, agilidade, arma):
   return((forca * agilidade) + arma)
    
#É possivel salvar o returno de uma função dentro de uma variável
ataque = calcular_poder_ataque(10, 3, 7)

print('Poder de ataque:', ataque)
print('Poder de ataque:', calcular_poder_ataque(10, 3, 7))