'''
print("Primeiro")
print("Segundo")
print("Terceiro")
--------------------------------------------------------
nome = "Lucca"
idade = 19
ToF = True
flt = 3.54
valor = 1234.5678

print(type(nome))
print(type(idade))
print(type(ToF))
print(type(flt))

print(f"Voce tem {idade} anos")
print(f"{valor:.2f}")
print(f"{valor:.3f}")
print(f"{valor:.0f}")
--------------------------------------------------------
nota1 = 8
nota2 = 9.5

avg = (nota1 + nota2)/2

print(avg)
--------------------------------------------------------

def CalcularMedia(notas):
    total = sum(notas)
    count = len(notas)
    avg = total / count
    return avg

class Aluno:
    def __init__(self, nome, idade, notaMatematica, notaFisica, notaQuimica):
        self.nome = nome
        self.idade = idade
        self.notaMatematica = notaMatematica
        self.notaFisica = notaFisica
        self.notaQuimica = notaQuimica

aluno1 = Aluno("Bruno", 20, 73, 85, 61)

print(CalcularMedia([aluno1.notaFisica, aluno1.notaMatematica, aluno1.notaQuimica]))


nome = "Carlos"
salarioIni = 1500
bonus = salarioIni * 0.2

salarioFin = salarioIni + bonus

print(f"O salario final do {nome} é R${salarioFin:.0f}, com o bonus sendo de R${bonus:.0f}")
--------------------------------------------------------



class Vendedor:
    def __init__(self, nome, idade, salario, vendasMes):
        self.nome = nome
        self.idade = idade
        self.salario = salario
        self.vendasMes = vendasMes

def CalcularSalario(salario, vendas):
    salarioFinal = salario + vendas * 10
    return salarioFinal

Vendedor1 = Vendedor("Carlinhos", 43, 2000, 49)

print(f"O Pagamento final de {Vendedor1.nome} é {CalcularSalario(Vendedor1.salario, Vendedor1.vendasMes)} ")
'''

class Passageiro:
    def __init__(self, categoria, classe, prioritario, atraso):
        self.categoria = categoria
        self.classe = classe
        self.prioritario = prioritario
        self.atraso = atraso

def CalcularGrupo(categoria, classe, prioritario, atraso):
    grupo = 1

    match categoria:
        case "comum":
            grupo += 2
        case "prata":
            grupo += 1

    if classe == "economica":
        grupo += 1
    
    if atraso:
        grupo += 2
    
    if prioritario:
        grupo = 1
    
    return grupo

passageiros = [
    Passageiro("comum", "economica", False, True ),
    Passageiro("ouro", "economica", True, False ),
    Passageiro("prata", "executiva", False, False ),
    ]

def MostrarGrupos(listaPassageiros):
    for passageiro in listaPassageiros:
        grupo = CalcularGrupo(
            passageiro.categoria,
            passageiro.classe,
            passageiro.prioritario,
            passageiro.atraso
            )
        print(grupo)

MostrarGrupos(passageiros)    