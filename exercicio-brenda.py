while True:
 print("Sem potência")
 print("1-resolver problema")
 print("2-sair")
 op=int(input("Qual opção deseja calcular (digite a opção)"))
 if op==1:
    a=float(input("digite o valor de A"))
    b=float(input("digite o valor de B"))
    problema=((a+b)*(a+b)+3*a-b)/(a+b+1)
    print(f"O valor é:{problema}")
 elif op==2:
   print("saindo")
   break
 else:
    print("op inválida")