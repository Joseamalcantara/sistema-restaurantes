import os

restaurantes = [{'Nome': 'Praça', 'Categoria': 'Japonesa', 'Ativo': False},
                {'Nome': 'Pizza Suprema', 'Categoria': 'Italiana', 'Ativo': True},
                {'Nome': 'Cantina', 'Categoria': 'Italiana', 'Ativo': False}]

def exibir_nome_do_programa():
    """
    Exibe o nome do programa em formato estilizado no terminal.

    Returns:
        None
    """

    print("""\
    ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    ─██████████████─██████████████─██████████████───██████████████─████████████████──────██████████████─████████──████████ ██████████████ ████████████████───██████████████─██████████████─██████████████─
    ─██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██───██░░░░░░░░░░██─██░░░░░░░░░░░░██──────██░░░░░░░░░░██─██░░░░██──██░░░░██ ██░░░░░░░░░░██ ██░░░░░░░░░░░░██───██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
    ─██░░██████████─██░░██████░░██─██░░██████░░██───██░░██████░░██─██░░████████░░██──────██░░██████████─████░░██──██░░████ ██░░██████░░██ ██░░████████░░██───██░░██████████─██░░██████████─██░░██████████─
    ─██░░██─────────██░░██──██░░██─██░░██──██░░██───██░░██──██░░██─██░░██────██░░██──────██░░██───────────██░░░░██░░░░██   ██░░██──██░░██ ██░░██────██░░██───██░░██─────────██░░██─────────██░░██─────────
    ─██░░██████████─██░░██████░░██─██░░██████░░████─██░░██──██░░██─██░░████████░░██──────██░░██████████───████░░░░░░████   ██░░██████░░██ ██░░████████░░██───██░░██████████─██░░██████████─██░░██████████─
    ─██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░░░██─██░░██──██░░██─██░░░░░░░░░░░░██──────██░░░░░░░░░░██─────██░░░░░░██     ██░░░░░░░░░░██ ██░░░░░░░░░░░░██───██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
    ─██████████░░██─██░░██████░░██─██░░████████░░██─██░░██──██░░██─██░░██████░░████──────██░░██████████───████░░░░░░████   ██░░██████████ ██░░██████░░████───██░░██████████─██████████░░██─██████████░░██─
    ─────────██░░██─██░░██──██░░██─██░░██────██░░██─██░░██──██░░██─██░░██──██░░██────────██░░██───────────██░░░░██░░░░██   ██░░██         ██░░██──██░░██─────██░░██─────────────────██░░██─────────██░░██─
    ─██████████░░██─██░░██──██░░██─██░░████████░░██─██░░██████░░██─██░░██──██░░██████────██░░██████████─████░░██──██░░████ ██░░██         ██░░██──██░░██████─██░░██████████─██████████░░██─██████████░░██─
    ─██░░░░░░░░░░██─██░░██──██░░██─██░░░░░░░░░░░░██─██░░░░░░░░░░██─██░░██──██░░░░░░██────██░░░░░░░░░░██─██░░░░██──██░░░░██ ██░░██         ██░░██──██░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
    ─██████████████─██████──██████─████████████████─██████████████─██████──██████████────██████████████─████████──████████ ██████         ██████──██████████─██████████████─██████████████─██████████████─
    ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    """)

def exibir_opcoes():
    """
    Exibe o menu principal com as opções disponíveis ao usuário.

    Returns:
        None
    """
    print("""
1. Cadastrar restaurante
2. Listar restaurante
3. Ativar restaurante
4. Sair
""")

def voltar_menu_principal():
    """
    Aguarda uma interação do usuário e retorna ao menu principal.

    Returns:
        None
    """
    input('\nDigite uma tecla para voltar ao menu')
    main()

def subtitulo(texto):
    """
    Limpa o terminal e exibe um subtítulo formatado.

    Args:
        texto (str): Texto a ser exibido como subtítulo.

    Returns:
        None
    """
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
    linhas = '*' * (len(texto) + 4)
    print(f'{linhas}\n{texto.center(len(linhas))}\n{linhas}\n')

def finalizar_app():
    """
    Exibe mensagem de encerramento do programa.

    Returns:
        None
    """
    subtitulo('Programa encerrado!\n')

def opcao_invalida():
    """
    Exibe mensagem de erro para opção inválida e retorna ao menu.

    Returns:
        None
    """

    print('Opção invalida\n')
    voltar_menu_principal()

def cadastrar_restaurante():
    """
    Cadastra um novo restaurante na lista global.

    Solicita ao usuário:
        - Nome do restaurante
        - Categoria

    O restaurante é adicionado com status inicial 'Ativo = False'.

    Returns:
        None
    """
    subtitulo('Cadastro de novos restaurantes\n')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Qual categoria o restaurante {nome_do_restaurante} pertence: ')
    dados_do_restaurante = {'Nome': nome_do_restaurante, 'Categoria': categoria, 'Ativo': False}
    restaurantes.append(dados_do_restaurante)
    subtitulo(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    main()

def listar_restaurantes():
    """
    Lista todos os restaurantes cadastrados com suas informações.

    Exibe:
        - Nome
        - Categoria
        - Status (Ativo/Inativo)

    Returns:
        None
    """

    subtitulo('Lista os restaurantes\n')
    print(f'{"Nome do restaurante".ljust(22)} | {"Categoria".ljust(20)} | {"Status"}')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['Nome']
        categoria = restaurante['Categoria']
        ativo = restaurante['Ativo']
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_menu_principal()

def ativar_restaurante():
    """
    Alterna o estado (ativo/inativo) de um restaurante.

    O usuário informa o nome do restaurante. Se encontrado,
    o status é invertido.

    Returns:
        None
    """

    subtitulo("Alterar estado do restalrnte")
    nome_do_restaurante = input('Digite o nome do restalrante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_do_restaurante == restaurante['Nome']:
            restaurante_encontrado = True
            restaurante['Ativo'] = not restaurante['Ativo']
            msg = f'O restarante {nome_do_restaurante} foi ativado com sucesso' if restaurante['Ativo'] else f'O restaurante {nome_do_restaurante} foi desativado com sucesso'
            print(msg)

    if not restaurante_encontrado:
        print(f'O restaurante {nome_do_restaurante} não foi encontrado!')

    voltar_menu_principal()

def escolher_opcao():
    """
    Lê a opção do usuário e direciona para a funcionalidade correspondente.

    Tratamento de erro:
        - Caso o valor não seja inteiro ou seja inválido, chama 'opcao_invalida'.

    Returns:
        None
    """

    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        # print(f'Você escolheu a opção {opcao_escolhida}!')

        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            ativar_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()

    except:
        opcao_invalida()

def main():
    """
    Função principal do sistema.

    Responsável por:
        - Exibir interface inicial
        - Mostrar opções
        - Capturar escolha do usuário

    Returns:
        None
    """

    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()
