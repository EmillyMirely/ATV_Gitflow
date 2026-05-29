while True:
    print("-" * 30)
    horas = float(input("Digite a quantidade de horas trabalhadas: "))
    valor = float(input("Digite o valor da hora trabalhada: "))
    
    s_atual = horas * valor
    s_novo = (1 + (horas ** 1.5) / (valor ** 2.5)) * s_atual
    
    print(f"Salário Atual: R$ {s_atual:.2f}")
    print(f"Salário com Bônus: R$ {s_novo:.2f}")