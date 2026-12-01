#print ('/nMédia de Produção por funcionarios')
#print(30*"=")


#try:
    #total_produtos = float(input('Vendidos: '))
   # vendedores = int(input('Vendidos: '))

  #  media = total_produtos / vendedores
 #   print(f'Média: {media}')

#except ValueError: )()()()()() 1 error tratato )()()())()
#    print(f'/n error !!! Infome apenas numero...')
#----------------------------------------------------------------------

# print ('/nMédia de Produção por funcionarios')
# print(30*"=")


# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Vendidos: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:   )()()()()(Erro separado ()()()()()
#    print(f'/n error !!! Infome apenas numero...')
 
# except ZeroDivisionError:  )()()()()(Erro separado ()()()()()
#     print(f'/n error !!! qtd de Vendedores nao pode ser Zero...')
#------------------------------------------------------------------------------
# print ('/nMédia de Produção por funcionarios')
# print(30*"=")


# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Vendidos: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except (ValueError,ZeroDivisionError): ()()()()(Error junto )()()()()
#    print(f'/n Error:Nao digite letras e nem Zero para vendedores ')
 #---------------------------------------------------------------------------------
print ('/nMédia de Produção por funcionarios')
print(30*"=")


try:
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Vendidos: '))

    media = total_produtos / vendedores
    print(f'Média: {media}')

except (ValueError,ZeroDivisionError):
   print(f'/n Error:Nao digite letras e nem Zero para vendedores ')

except KeyboardInterrupt :
    print('\n Programa encerrado Pelo usuario ')

