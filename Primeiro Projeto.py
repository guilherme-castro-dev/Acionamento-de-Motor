# Variaveis começão "Desligada" por segurança e verificação
motor = False
hz60 = False
hz80 = False
hz100 = False
hz120 = False

# Funções das frequências
def frequencia(hz60):
    return True
def frequencia(hz80):
    return True
def frequencia(hz100):
    return True
def frequencia(hz120):
    return True

# Função do Menu do Acionamento do Motor
def acionamento():
    global motor
    while True:
        comando = input('Enter a option: "Start", "Stop", "Frequency", "Exit", "Stats": ')
        if comando == 'Start' or comando == 'start':
            motor = True
            print('Motor ON/Ligado')
        elif comando == 'Stop' or comando == 'stop':
            print('Motor OFF/Desligado')
            motor = False
        elif comando == 'Exit' or comando == 'exit':
            print('Leaving the program...')
            break
        elif comando == 'Status' or comando == 'status':
            print('Motor Stats/Status do Motor: ',"ON/Ligado" if motor == True else "OFF/Desligado")
        elif comando == 'Frequency' or comando == 'frequency':
             return True
        else:
            print('Invalid Command...')

# Variaveis com as Funções    
feq = acionamento()
hz60 = frequencia(hz60)
hz80 = frequencia(hz80)
hz100 = frequencia(hz100)
hz120 = frequencia(hz120)

# Acionamento das frequências
if feq == True:
    opcao = input('Enter a frequency: "60Hz", "80Hz", "100Hz", "120Hz": ')
    if opcao == '60Hz' or '60hz' or '60':
        frequencia(hz60)
        print('Motor Frequency: 60Hz')
    elif opcao == '80Hz' or '80hz' or '80':
        frequencia(hz80)
        print('Motor Frequency: 80Hz')
    elif opcao == '100Hz' or '100hz' or '100':
        frequencia(hz100)
        print('Motor Frequency: 100Hz')
    elif opcao == '120Hz' or '120hz' or '120':
        frequencia(hz120)
        print('Motor Frequency: 120Hz')
    else:
        print('Invalid Command...')
acionamento()
