produtos = ['SHAMPOO', 'COLEIRA', 'RAÇÃO', 'CASINHA', 'PATINHO DE BORRACHA', 'BOLINHA', 'CAMA']
precoprodutos = [40.0, 35.0, 50.0, 100.0, 15.0, 12.0, 50.0]
quantidadeprodutos = [10, 12, 20, 12, 8, 8, 10]
tamanhoracao = ['PEQUENA', 'MÉDIA', 'GRANDE']
quantidaderacao = [10, 10, 10]
precoracao = [30.0, 55.0, 80.0]
pets = ['CACHORRO', 'GATO', 'PEIXE', 'PAPAGAIO', 'COELHO', 'HAMSTER']
precopets = [500.0, 250.0, 50.0, 50.0, 150.0, 120.0]
quantidadepets = [15, 12, 10, 5, 7, 8]
servicos = ['BANHO E TOSA', 'CONSULTA', 'HOSPEDAGEM', 'ADESTRAMENTO', 'PASSEIO GUIADO']
precoservicos = [200.0, 350.0, 150.0, 200.0, 130.0]
usuarios = []
agendamentos = []
data = []
horario = []


while True:                                    
    print('======= Bem vindo à página de cadastro/login! =======')
    print('1 - Cadastrar usuário')
    print('2 - Login')
    opcaocadastrologin = input('Escolha a opção desejada:')


    if opcaocadastrologin == '1':
        nome = input('Digite seu nome:').strip()
        nascimento = input('Digite sua data de nascimento:')
        tipo = input('Tipo (Admin ou cliente):').strip().upper()
        email_cadastro = input('Digite seu e-mail:').strip()
        while '@' not in email_cadastro or '.com' not in email_cadastro:
            print('E-mail invalido!')
            email_cadastro = input('Digite seu e-mail novamente:').strip()
        senha_cadastro = input('Digite sua senha:').strip()
        novo_usuario = [nome, nascimento, tipo.upper(), email_cadastro, senha_cadastro]
        usuarios.append(novo_usuario)
        print('Usuário cadastrado com sucesso!')
    
   
    elif opcaocadastrologin == '2':
        usuariologado = []
        while not usuariologado:
            email_login = input('E-mail:').strip()
            senha_login = input('Senha:').strip()
            encontrado = False    
            for usuario in usuarios:
                if usuario[3] == email_login and usuario[4] == senha_login:
                    usuariologado = usuario
                    encontrado = True
                    break
        
            if encontrado:
                print('Login realizado com sucesso!')
            else:
                print('E-mail ou senha inválidos! Tente novamente.')
        
        if usuariologado:
            carrinho = []

            if usuariologado[2] == 'CLIENTE':
                while True:
                    print('======= MENU CLIENTE =======')
                    print('1 - Comprar produtos')
                    print('2 - Comprar pet/s')
                    print('3 - Comprar ração')
                    print('4 - Fazer agendamento')
                    print('5 - Ver agendamentos')
                    print('6 - Ver carrinho')
                    print('7 - Finalizar compra')
                    print('0 - Voltar')
                    opcao_cliente = input('Escolha a opção desejada:')


                    if opcao_cliente == '1':
                        print('Produtos disponíveis:')
                        for i in range(len(produtos)):
                            print(f'{produtos[i]} | Preço: R${precoprodutos[i]} | Estoque: {quantidadeprodutos[i]}')
                        qual_produto = input('Qual produto você deseja comprar?').strip().upper()                        
                        if qual_produto in produtos:
                            i = produtos.index(qual_produto)
                            if quantidadeprodutos[i] > 0:
                                quantidadeprodutos[i] -= 1
                                carrinho.append(['Produto', produtos[i], precoprodutos[i]])
                                print(f'Produto {produtos[i]} adicionado ao carrinho por R${precoprodutos[i]}')
                            else:
                                print('Produto esgotado!')
                        else: 
                            print('Produto não encontrado!')

                    
                    elif opcao_cliente == '2':
                        print('Pets disponíveis')
                        for i in range(len(pets)):
                            print(f'{pets[i]} | Preço: R${precopets[i]} | Estoque: {quantidadepets[i]}')
                        qual_pet = input('Qual pet você deseja comprar?').strip().upper()
                        if qual_pet in pets:
                            i = pets.index(qual_pet)
                            if quantidadepets[i] > 0:
                                quantidadepets[i] -= 1
                                carrinho.append(['Pet', pets[i], precopets[i]])
                                print(f'Pet {pets[i]} adiciaonado ao carrinho por R${precopets[i]}')
                            else:
                                print('Pet esgotado!')
                        else:
                            print('Pet não encontrado!')
                                
                    
                    elif opcao_cliente == '3':
                        print('Rações disponíveis por tamanho:')
                        for i in range(len(tamanhoracao)):
                            print(f'{tamanhoracao[i]} | Preço: R${precoracao[i]} | Estoque: {quantidaderacao[i]}')
                        escolha_racao = input('Qual tamanho de ração você deseja comprar ? (pequena/média/grande):').strip().upper()
                        if escolha_racao in tamanhoracao:
                            i = tamanhoracao.index(escolha_racao)
                            if quantidaderacao[i] > 0:
                                quantidaderacao[i] -= 1
                                carrinho.append(['Ração', tamanhoracao[i], precoracao[i]])
                                print(f'Ração {tamanhoracao[i]} adicionada ao carrinho por R${precoracao[i]}')
                            else:
                                print('Ração esgotada!')
                        else:
                            print('Tamanho de ração não encontrado!')

                    
                    elif opcao_cliente == '4':
                        print('Serviços disponíveis:')
                        for i in range(len(servicos)):
                            print(f'{servicos[i]} | Preço R${precoservicos[i]}')
                        escolha_servico = input('Escolha o serviço desejado:').strip().upper()
                        
                        if escolha_servico in servicos:
                            escolha_data = input('Informe a data desejada (ex: 04/11/2025):')
                            escolha_horario = input('Informe o horário desejado (ex: 15:00):')
                            i = servicos.index(escolha_servico)
                            carrinho.append(['Serviços', servicos[i], precoservicos[i]])
                            print(f'Serviço {servicos[i]} adicionado ao carrinho por R$ {precoservicos[i]}')
                            agendamentos.append([escolha_servico, escolha_data, escolha_horario])
                            data.append(escolha_data)
                            horario.append(escolha_horario)
                            print(f'{escolha_servico} agendado para {escolha_data} às {escolha_horario}!')
                        else:
                            print('Serviço inválido!')

                        
                    elif opcao_cliente == '5':
                        print('Agendamentos marcados:')
                        if not agendamentos:
                            print('Nenhum agendamento encontrado!')
                        else:
                            for agendamento in agendamentos:
                                print(f'{agendamento[0]} em {agendamento[1]} às {agendamento[2]}!')


                    elif opcao_cliente == '6':
                        if not carrinho:
                            print('Carrinho vazio!')
                        else:
                            print('Itens no carrinho:')
                            for i in range(len(carrinho)):
                                print(f'{i+1} - {carrinho[i][0]}: {carrinho[i][1]} | R${carrinho[i][2]}')
                            editar = input('Deseja remover algum item ? (sim/não):').strip().lower()
                            if editar == 'sim':
                                indice = int(input('Digite o número do item que você deseja remover:')) - 1
                                if 0 <= indice < len(carrinho):
                                    item_removido = carrinho[indice]
                                    tipo_item = item_removido[0]
                                    nome_item = item_removido[1]
                                
                                    if tipo_item == 'Produto':
                                        if nome_item in produtos:
                                            i = produtos.index(nome_item)
                                            quantidadeprodutos[i] += 1
                                
                                    elif tipo_item == 'Pet':
                                        if nome_item in pets:
                                            i = pets.index(nome_item)
                                            quantidadepets[i] += 1       

                                    elif tipo_item == 'Ração':
                                        if nome_item in tamanhoracao:
                                            i = tamanhoracao.index(nome_item)
                                            quantidaderacao[i] += 1   

                                    carrinho.pop(indice)
                                    print(f'Item {nome_item} removido do carrinho, o estoque foi revertido!')
                            
                                else:
                                    print('índice inválido!')

                    
                    elif opcao_cliente == '7':
                        if not carrinho:
                            print('Carrinho vazio!')
                        else:
                            total = 0
                            for item in carrinho:
                                total += item[2]
                            
                            print(f'Total da compra: R${total:.2f}')
                            if total >= 500:
                                desconto = total * 0.10
                                total -= desconto
                                print(f'Desconto de 10% aplicado! Novo valor: R${total:.2f}')

                            print('======= Formas de pagamento! =======')
                            print('1 - Cartão/Crédito')
                            print('2 - Cartão/Débito')
                            print('3 - Pix')
                            print('4 - Dinheiro')
                            forma_de_pagamento = input('Escolha a forma de pagamento:')
                            formadepagamento = 0
                            if forma_de_pagamento == '1':
                                formadepagamento = 'Cartão/Crédito'
                            elif forma_de_pagamento == '2':
                                formadepagamento = 'Cartão/Débito'
                            elif forma_de_pagamento == '3':
                                formadepagamento = 'Pix'
                            elif forma_de_pagamento == '4':
                                formadepagamento = 'Dinheiro'
                                
                            if forma_de_pagamento:   
                                print(f'Compra finalizada com sucesso via {formadepagamento}! Agradeçemos a preferência e volte sempre!')
                                carrinho = []
                            else:
                                print('Forma de pagamento inválida! Tente novamente.')

                    elif opcao_cliente == '0':
                        break 
                    else: 
                        print('Opção inválida!')


            elif usuariologado[2] == 'ADMIN':
                while True:
                    print('=======MENU ADMIN=======')
                    print('1 - Cadastrar produto')
                    print('2 - Alterar produto')
                    print('3 - Deletar produto')
                    print('4 - Listar todos os produtos')
                    print('5 - Filtrar produtos')
                    print('6 - Cadastrar pet')
                    print('7 - Alterar pet')
                    print('8 - Deletar pet')
                    print('9 - Listar todos os pets')
                    print('10 - Filtrar pets')
                    print('11 - Ver agendementos')
                    print('0 - Voltar')
                    opcao_admin = input('Digite a opção desejada:')


                    if opcao_admin == '1':
                        novo_produto = input('Nome do novo produto:').strip()
                        preco_produto = float(input('Preço do produto:'))
                        quantidade_produto = int(input('Quantidade em estoque:'))
                        produtos.append(novo_produto)
                        precoprodutos.append(preco_produto)
                        quantidadeprodutos.append(quantidade_produto)
                        print(f'Produto {novo_produto} cadastrado com sucesso!')


                    elif opcao_admin == '2':
                        print('Produtos disponíveis:')
                        for i in range(len(produtos)):
                            print(f'{i+1} - {produtos[i]} | Preço: R${precoprodutos[i]} | Estoque: {quantidadeprodutos[i]}')
                        indice_produto = int(input('Digite o número do produto que você deseja alterar:')) - 1
                        if 0 <= indice_produto < len(produtos):
                            produtos[indice_produto] = input('Novo nome do produto:').strip()
                            precoprodutos[indice_produto] = float(input('Novo preço do produto:'))
                            quantidadeprodutos[indice_produto] = int(input('Nova quantidade:'))
                            print('Produto aleterado com sucesso!')
                        else:
                            print('Produto inválido!')


                    elif opcao_admin == '3':
                        print('Produtos disponíveis:')
                        for i in range(len(produtos)):
                            print(f'{i+1} - {produtos[i]}')
                        indice_produto = int(input('Digite o número do produto que você deseja deletar:')) - 1
                        if 0 <= indice_produto < len(produtos):
                            print(f'Produto {produtos[indice_produto]} removido!')
                            produtos.pop(indice_produto)
                            precoprodutos.pop(indice_produto)
                            quantidadeprodutos.pop(indice_produto)
                        else:
                            print('Produto inválido!')

                    
                    elif opcao_admin == '4':
                        print('Lista de todos os produtos:')
                        for i in range(len(produtos)):
                            print(f'{produtos[i]} | Preço: R${precoprodutos[i]} | Estoque: {quantidadeprodutos[i]}')


                    elif opcao_admin == '5':
                        filtro_produto = input('Digite parte do nome do produto para filtrar:').strip().lower()
                        print('Produtos filtrados:')
                        for i in range (len(produtos)):
                            if filtro_produto in produtos [i].lower():
                                print(f'{produtos[i]} | Preço: R${precoprodutos[i]} | Estoque: {quantidadeprodutos[i]}')


                    elif opcao_admin == '6':
                        novo_pet = input('Nome do novo pet:').strip()
                        preco_pet = float(input('Preço do pet:'))
                        quantidade_pet = int(input('Quantidade em estoque:'))
                        pets.append(novo_pet)
                        precopets.append(preco_pet)
                        quantidadepets.append(quantidade_pet)
                        print(f'Pet {novo_pet} cadastrado com sucesso!')


                    elif opcao_admin == '7':
                        print('Pets disponíveis:')
                        for i in range(len(pets)):
                            print(f'{i+1} - {pets[i]} | Preço: R${precopets[i]} | Estoque: {quantidadepets[i]}')
                        indice_pet = int(input('Digite o número do pet que você deseja alterar:')) - 1
                        if 0 <= indice_pet < len(pets):
                            pets[indice_pet] = input('Novo nome do produto:').strip()
                            precopets[indice_pet] = float(input('Novo preço do pet:'))
                            quantidadepets[indice_pet] = int(input('Nova quantidade:'))
                            print('Pet aleterado com sucesso!')
                        else:
                            print('Pet inválido!')


                    elif opcao_admin == '8':
                        print('Pets disponíveis:')
                        for i in range(len(pets)):
                            print(f'{i+1} - {pets[i]}')
                        while True:
                            indice_pet = input('Digite o número do pet que você deseja deletar:')
                            valido = True
                            if not indice_pet:
                                valido = False
                            else:
                                for i in range(len(indice_pet)):
                                    caractere = indice_pet[i]
                                    if not ('0' <= caractere <= '9'):
                                        valido = False
                                        break
                            
                            if valido:
                                break
                            else:
                                print('Entrada inválida! Digite apenas o número do pet.')

                        indicepet = int(indice_pet) - 1

                        if 0 <= indicepet < len(pets):
                            print(f'Pet {pets[indicepet]} removido!')
                            pets.pop(indicepet)
                            precopets.pop(indicepet)
                            quantidadepets.pop(indicepet)
                        else:
                            print('Pet inválido!')

                   
                    elif opcao_admin == '9':
                        print('Lista de todos os pets:')
                        for i in range(len(pets)):
                            print(f'{pets[i]} | Preço: R${precopets[i]} | Estoque: {quantidadepets[i]}')

                    
                    elif opcao_admin == '10':
                        filtro_pet = input('Digite parte do nome do pet para filtrar:').strip().lower()
                        print('Pets filtrados:')
                        for i in range (len(pets)):
                            if filtro_pet in pets [i].lower():
                                print(f'{pets[i]} | Preço: R${precopets[i]} | Estoque: {quantidadepets[i]}')


                    elif opcao_admin == '11':
                        print('Agendamentos realizados:')
                        if not agendamentos:
                            print('Nenhum agendamento encontrado!')
                        else:
                            for agendamento in agendamentos:
                                print(f'{agendamento[0]} em {agendamento[1]} às {agendamento[2]}')

                    
                    elif opcao_admin == '0':
                        break 
                    else:
                        print('Opção inválida!')    

                        

    
   

    


        
             
        
                                         


