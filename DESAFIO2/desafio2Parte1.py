listaEquipes = []
listaNomeEquipes = []
listaCidadesEquipes = []
listaTreinadores = []
listaIndicadores = []
listaPartidas = []


def exibir_menu():
    print(
        "\nCHAMPPY | MENU PRINCIPAL\n"
        "1 - Cadastrar equipe\n"
        "2 - Listar equipes\n"
        "3 - Registrar partida\n"
        "4 - Consultar equipe\n"
        "5 - Consultar resultados\n"
        "6 - Exibir classificação\n"
        "7 - Consultar resumo do campeonato\n"
        "0 - Encerrar aplicação"
    )


def cadastrar_equipe():
    print("\nCadastro da equipe:")
    codigoEquipe = input("Código da equipe: ").strip()

    if codigoEquipe == "":
        print("Erro, o código da equipe deve ser informado!")
    elif codigoEquipe in listaEquipes:
        print("Erro, código de equipe já cadastrado!")
    else:
        nomeEquipe = input("Nome da equipe: ").strip()
        if nomeEquipe == "":
            print("Erro, a equipe deve ter um nome cadastrado!")
        elif nomeEquipe.lower() in [nome.lower() for nome in listaNomeEquipes]:
            print("Erro, nome de equipe já cadastrado!")
        else:
            cidadeOrigem = input("Cidade de origem: ").strip()
            if cidadeOrigem == "":
                print("Erro, a cidade de origem deve ser cadastrada!")
            else:
                nomeTreinador = input("Nome do treinador: ").strip()
                if nomeTreinador == "":
                    print("Erro, o nome do treinador deve ser informado!")
                else:
                    listaEquipes.append(codigoEquipe)
                    listaNomeEquipes.append(nomeEquipe)
                    listaCidadesEquipes.append(cidadeOrigem)
                    listaTreinadores.append(nomeTreinador)
                    indicadores = {
                        "PJ": 0, "V": 0, "E": 0, "D": 0,
                        "GP": 0, "GC": 0, "SG": 0, "PTS": 0
                    }
                    listaIndicadores.append(indicadores)
                    print("\nEquipe cadastrada com sucesso!")


def listar_equipes():
    if not listaEquipes:
        print("Listagem:\nSem equipes cadastradas")
    else:
        print("\n|Equipes Cadastradas|")
        for i in range(len(listaEquipes)):
            print(f"\nCódigo da equipe: {listaEquipes[i]}")
            print(f"Equipe: {listaNomeEquipes[i]}")
            print(f"Treinador da equipe: {listaTreinadores[i]}")
            print(f"Cidade de origem da equipe: {listaCidadesEquipes[i]}")


def registrar_partida():
    print("\n|Registro de partidas|")
    if len(listaEquipes) < 2:
        print("É necessário cadastrar pelo menos duas equipes.")
        return

    casa = input("Qual o código da equipe mandante: ").strip()
    if casa not in listaEquipes:
        print("Erro, equipe mandante não cadastrada!")
        return

    visitante = input("Qual o código da equipe visitante: ").strip()
    if visitante not in listaEquipes:
        print("Erro, equipe visitante não cadastrada!")
        return
    if casa == visitante:
        print("Erro, uma equipe não pode jogar contra si mesma!")
        return

    try:
        golsCasa = int(input("Quantos gols a equipe mandante fez: "))
        golsVisitante = int(input("Quantos gols a equipe visitante fez: "))
        if golsCasa < 0 or golsVisitante < 0:
            print("Erro, gols devem ser números inteiros maiores ou iguais a zero.")
            return
    except ValueError:
        print("Erro, informe a quantidade de gols usando números inteiros.")
        return

    for partida in listaPartidas:
        if partida["mandante"] == casa and partida["visitante"] == visitante:
            print("Erro, esta partida já foi registrada com este mando de campo!")
            return

    listaPartidas.append({
        "codigo": f"P{len(listaPartidas) + 1:03}",
        "mandante": casa,
        "visitante": visitante,
        "gols_mandante": golsCasa,
        "gols_visitante": golsVisitante
    })

    posicao_casa = listaEquipes.index(casa)
    posicao_visitante = listaEquipes.index(visitante)

    listaIndicadores[posicao_casa]["PJ"] += 1
    listaIndicadores[posicao_visitante]["PJ"] += 1
    listaIndicadores[posicao_casa]["GP"] += golsCasa
    listaIndicadores[posicao_casa]["GC"] += golsVisitante
    listaIndicadores[posicao_casa]["SG"] = (
        listaIndicadores[posicao_casa]["GP"] - listaIndicadores[posicao_casa]["GC"]
    )
    listaIndicadores[posicao_visitante]["GP"] += golsVisitante
    listaIndicadores[posicao_visitante]["GC"] += golsCasa
    listaIndicadores[posicao_visitante]["SG"] = (
        listaIndicadores[posicao_visitante]["GP"] - listaIndicadores[posicao_visitante]["GC"]
    )

    print("\n--- Resultado ---")
    if golsCasa > golsVisitante:
        print(f"Vitória da equipe mandante ({casa})!")
        listaIndicadores[posicao_casa]["V"] += 1
        listaIndicadores[posicao_casa]["PTS"] += 3
        listaIndicadores[posicao_visitante]["D"] += 1
    elif golsVisitante > golsCasa:
        print(f"Vitória da equipe visitante ({visitante})!")
        listaIndicadores[posicao_visitante]["V"] += 1
        listaIndicadores[posicao_visitante]["PTS"] += 3
        listaIndicadores[posicao_casa]["D"] += 1
    else:
        print("Empate!")
        listaIndicadores[posicao_casa]["E"] += 1
        listaIndicadores[posicao_casa]["PTS"] += 1
        listaIndicadores[posicao_visitante]["E"] += 1
        listaIndicadores[posicao_visitante]["PTS"] += 1

    print("Partida registrada com sucesso!")
    print(f"Código da partida: {listaPartidas[-1]['codigo']}")


def consultar_equipe():
    print("\nDesempenho da Equipe:")
    codigoBusca = input("Insira o código da equipe desejada: ").strip()
    if codigoBusca in listaEquipes:
        indice = listaEquipes.index(codigoBusca)
        indicadores = listaIndicadores[indice]
        print(
            f"\nCódigo: {listaEquipes[indice]}"
            f"\nEquipe: {listaNomeEquipes[indice]}"
            f"\nCidade: {listaCidadesEquipes[indice]}"
            f"\nTreinador: {listaTreinadores[indice]}"
            f"\nPartidas jogadas: {indicadores['PJ']}"
            f"\nVitórias: {indicadores['V']}"
            f"\nEmpates: {indicadores['E']}"
            f"\nDerrotas: {indicadores['D']}"
            f"\nGols marcados: {indicadores['GP']}"
            f"\nGols sofridos: {indicadores['GC']}"
            f"\nSaldo de gols: {indicadores['SG']:+}"
            f"\nPontos conquistados: {indicadores['PTS']}"
        )
    else:
        print("Erro, código de equipe inexistente!")


def consultar_resultados():
    print("\nConsulta de Resultados:")
    if not listaPartidas:
        print("Ainda não existem partidas registradas.")
        return

    consulta = input(
        "Insira o código da partida ou pressione ENTER para listar todas: "
    ).strip()
    encontrado = False

    for partida in listaPartidas:
        if consulta == "" or partida["codigo"].lower() == consulta.lower():
            indice_casa = listaEquipes.index(partida["mandante"])
            indice_visitante = listaEquipes.index(partida["visitante"])
            print(
                f"\n{partida['codigo']} | {listaNomeEquipes[indice_casa]} "
                f"{partida['gols_mandante']} x {partida['gols_visitante']} "
                f"{listaNomeEquipes[indice_visitante]}"
            )
            encontrado = True

    if not encontrado:
        print("Erro, código de partida inexistente!")


def exibir_classificacao():
    print("\n|Classificação|")
    if not listaEquipes:
        print("Sem equipes cadastradas")
        return

    ranking = []
    for i in range(len(listaEquipes)):
        ranking.append((
            i, listaIndicadores[i]["PTS"], listaIndicadores[i]["V"],
            listaIndicadores[i]["SG"], listaIndicadores[i]["GP"]
        ))

    # Ordenação estável: alfabética primeiro, critérios numéricos depois.
    ranking.sort(key=lambda equipe: listaNomeEquipes[equipe[0]].lower())
    ranking.sort(
        key=lambda equipe: (equipe[1], equipe[2], equipe[3], equipe[4]),
        reverse=True
    )

    print("\nPos. | Equipe | PJ | V | E | D | GP | GC | SG | PTS")
    for posicao, equipe in enumerate(ranking, start=1):
        i = equipe[0]
        indicadores = listaIndicadores[i]
        print(
            f"{posicao}. | {listaNomeEquipes[i]} | "
            f"{indicadores['PJ']} | {indicadores['V']} | "
            f"{indicadores['E']} | {indicadores['D']} | "
            f"{indicadores['GP']} | {indicadores['GC']} | "
            f"{indicadores['SG']:+} | {indicadores['PTS']}"
        )


def resumo_campeonato():
    print("\n|Resumo do campeonato|")
    total_gols = sum(
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in listaPartidas
    )
    print(f"Equipes cadastradas: {len(listaEquipes)}")
    print(f"Partidas registradas: {len(listaPartidas)}")
    print(f"Gols marcados: {total_gols}")

    if listaPartidas:
        mediaGols = total_gols / len(listaPartidas)
        print(f"Média de gols por partida: {mediaGols:.2f}")
        empates = sum(
            1 for partida in listaPartidas
            if partida["gols_mandante"] == partida["gols_visitante"]
        )
        vencedores = sum(
            1 for partida in listaPartidas
            if partida["gols_mandante"] != partida["gols_visitante"]
        )
        print(f"Partidas terminadas em empate: {empates}")
        print(f"Partidas terminadas com vencedor: {vencedores}")
    else:
        print("Ainda não existem partidas registradas.")
        print("Não há dados suficientes para calcular a média de gols.")
        print("Partidas terminadas em empate: 0")
        print("Partidas terminadas com vencedor: 0")


while True:
    exibir_menu()
    try:
        resposta = int(input("Informe a opção desejada: "))
    except ValueError:
        print("Erro, informe uma opção usando números inteiros!")
        continue

    if resposta < 0 or resposta > 7:
        print("Erro, selecione uma opção válida!")
        continue

    match resposta:
        case 0:
            print("Encerrando o CHAMPPY...")
            break
        case 1:
            cadastrar_equipe()
        case 2:
            listar_equipes()
        case 3:
            registrar_partida()
        case 4:
            consultar_equipe()
        case 5:
            consultar_resultados()
        case 6:
            exibir_classificacao()
        case 7:
            resumo_campeonato()
