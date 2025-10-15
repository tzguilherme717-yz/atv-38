# Classificação de Temperatura de CPU com Risco
# Receba a temperatura da CPU e mostre o status:
# Até 50°C → “Normal”
# De 51°C a 70°C → “Atenção”
# Acima de 70°C → “Crítico”
# E se o valor for negativo ou acima de 150°C, exiba “Erro: leitura inválida.”

# try: tenta executar um bloco de código que pode causar erro (ex.: conversão de tipo).
# except: captura e trata o erro caso ele ocorra, evitando que o programa pare.
try:
    tcpu = int(input("Digite a temperatura da CPU (°C): ").strip())
except ValueError:
    print("Erro: leitura inválida.")
else:
    if tcpu < 0 or tcpu > 150:
        print("Erro: leitura inválida.")
    elif tcpu <= 50:
        print("Normal")
    elif tcpu <= 70:
        print("Atenção")
    else:
        print("Crítico")