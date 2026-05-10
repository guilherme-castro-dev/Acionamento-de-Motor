# Variaveis começão "Desligada" por segurança e verificação
motor = False
hz60 = False
hz80 = False
hz100 = False
hz120 = False

  

# Função do Menu do Acionamento do Motor
def acionamento(motor, opcao):

    while True:
        comando = input('Enter a option: "Start", "Stop", "Frequency", "Exit", "Status": ')

        if comando == 'Start' or comando == 'start':
            motor = True
            print('Motor ON/Ligado')

        elif comando == 'Stop' or comando == 'stop':
            motor = False
            print('Motor OFF/Desligado')
            
        elif comando == 'Status' or comando == 'status':
            if motor == True:
                print('Motor Status: ON/Ligado')
                print(f'Motor Frequency: {opcao}Hz')
            else:
                print('Motor Status: OFF/Desligado')

        elif comando == 'Frequency' or comando == 'frequency':
            if motor:
                opcao = int(input('Enter a frequency: "60Hz", "80Hz", "100Hz", "120Hz": '))
                if opcao == 60 or opcao == 80 or opcao == 100 or opcao == 120: 
                    print(f'Motor Frequency: {opcao}Hz')
                else:
                    print('Invalid Command...')

            else:
                print('Motor OFF/Desligado, Please Turn On...')

        elif comando == 'Exit' or comando == 'exit':
            raise SystemExit('Leaving Program...')


# Valores iniciais
motor = False
opcao = 0

# Recebe os novos valores
motor, opcao = acionamento(motor, opcao)

# Começa o Programa
acionamento()
