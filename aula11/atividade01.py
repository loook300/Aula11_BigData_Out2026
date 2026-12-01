
print (f'/nBem Vindo ao saque: saldo de  ({saldo}R$)')
print(40*"=")

try :

    saque = float(input('Informe o valor que deseja sacar: '))
    saldo = 1000
    valor_minimo = 10
           
except (ValueError) :
    print(f'/n Error:Nao digite letras  ')

except KeyboardInterrupt:
    print('Operação cancelada pelo usuario')

except Exception as e :
    print(f"Erro inesperado !!!{e}")

else:
    if saque > saldo:
        print('\nsaque maior que o salto ')
    elif saque < valor_minimo :
        print('\nsaque Minimo é de 10 R$')
    else:
       # saldo = saldo - saque
       # saldo -= saque
        print (f'\nsaldo é de {saldo}R$')

finally :
    print(f'\nOperação Finalizada ! ')

print ("\n Programa encerrado")

