print ('/nMédia de Produção por funcionarios')
print(40*"=")


try:
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Vendidos: '))

    media = total_produtos / vendedores
    

except Exception as e :
    print(f"Erro inesperado !!!{e}")

else :
    print(f'Média: {media}')

finally :
    print(f'Operação Finalizada ! ')

print ("\n Programa encerrado")