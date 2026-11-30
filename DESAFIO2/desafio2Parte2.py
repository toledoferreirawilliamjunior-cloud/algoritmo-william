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
        "8 - Alterar cadastro de equipe\n"
        "9 - Excluir equipe\n"
        "10 - Visualizar matriz de confrontos\n"
        "11 - Consultar análise estatística\n"
        "12 - Consultar ranking de aproveitamento\n"
        "13 - Realizar busca recursiva\n"
        "14 - Calcular total de gols por recursão\n"
        "15 - Gerar relatório consolidado\n"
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

    posicaoCasa = listaEquipes.index(casa)
    posicaoVisitante = listaEquipes.index(visitante)

    listaIndicadores[posicaoCasa]["PJ"] += 1
    listaIndicadores[posicaoVisitante]["PJ"] += 1
    listaIndicadores[posicaoCasa]["GP"] += golsCasa
    listaIndicadores[posicaoCasa]["GC"] += golsVisitante
    listaIndicadores[posicaoCasa]["SG"] = (
        listaIndicadores[posicaoCasa]["GP"] - listaIndicadores[posicaoCasa]["GC"]
    )
    listaIndicadores[posicaoVisitante]["GP"] += golsVisitante
    listaIndicadores[posicaoVisitante]["GC"] += golsCasa
    listaIndicadores[posicaoVisitante]["SG"] = (
        listaIndicadores[posicaoVisitante]["GP"] - listaIndicadores[posicaoVisitante]["GC"]
    )

    print("\n--- Resultado ---")
    if golsCasa > golsVisitante:
        print(f"Vitória da equipe mandante ({casa})!")
        listaIndicadores[posicaoCasa]["V"] += 1
        listaIndicadores[posicaoCasa]["PTS"] += 3
        listaIndicadores[posicaoVisitante]["D"] += 1
    elif golsVisitante > golsCasa:
        print(f"Vitória da equipe visitante ({visitante})!")
        listaIndicadores[posicaoVisitante]["V"] += 1
        listaIndicadores[posicaoVisitante]["PTS"] += 3
        listaIndicadores[posicaoCasa]["D"] += 1
    else:
        print("Empate!")
        listaIndicadores[posicaoCasa]["E"] += 1
        listaIndicadores[posicaoCasa]["PTS"] += 1
        listaIndicadores[posicaoVisitante]["E"] += 1
        listaIndicadores[posicaoVisitante]["PTS"] += 1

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
            indiceCasa = listaEquipes.index(partida["mandante"])
            indiceVisitante = listaEquipes.index(partida["visitante"])
            print(
                f"\n{partida['codigo']} | {listaNomeEquipes[indiceCasa]} "
                f"{partida['gols_mandante']} x {partida['gols_visitante']} "
                f"{listaNomeEquipes[indiceVisitante]}"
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
    totalGols = sum(
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in listaPartidas
    )
    print(f"Equipes cadastradas: {len(listaEquipes)}")
    print(f"Partidas registradas: {len(listaPartidas)}")
    print(f"Gols marcados: {totalGols}")

    if listaPartidas:
        mediaGols = totalGols / len(listaPartidas)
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


def alterarCadastro():
    print("\nAlterar cadastro de equipe:")
    equipeModificada = input("Escreva o código da equipe que você deseja modificar: ").strip()
    if equipeModificada not in listaEquipes:
        print("Erro, equipe não cadastrada!")
        return

    indice = listaEquipes.index(equipeModificada)
    print("\nO que deseja modificar?")
    print("1 - Nome da equipe")
    print("2 - Cidade")
    print("3 - Treinador")

    try:
        resposta = int(input("Escolha uma opção: "))
    except ValueError:
        print("Erro, escolha uma opção numérica!")
        return

    match resposta:
        case 1:
            novoNome = input("Escreva o novo nome da equipe: ").strip()
            if novoNome == "":
                print("Erro, equipe deve ter um nome!")
            elif novoNome.lower() in [nome.lower() for i, nome in enumerate(listaNomeEquipes) if i != indice]:
                print("Erro, nome da equipe já cadastrado!")
            else:
                listaNomeEquipes[indice] = novoNome
                print("Nome da equipe alterado com sucesso!")
        case 2:
            novaCidade = input("Escreva a nova cidade: ").strip()
            if novaCidade == "":
                print("Erro, a cidade deve ser informada!")
            else:
                listaCidadesEquipes[indice] = novaCidade
                print("Cidade alterada com sucesso!")
        case 3:
            novoTreinador = input("Escreva o novo treinador: ").strip()
            if novoTreinador == "":
                print("Erro, o nome do treinador deve ser informado!")
            else:
                listaTreinadores[indice] = novoTreinador
                print("Treinador alterado com sucesso!")
        case _:
            print("Erro, opção inválida!")


def excluir_equipe():
    print("\nExcluir equipe:")
    codigoExcluir = input("Informe o código da equipe que deseja excluir: ").strip()
    if codigoExcluir not in listaEquipes:
        print("Erro, equipe não cadastrada!")
        return

    indice = listaEquipes.index(codigoExcluir)
    if listaIndicadores[indice]["PJ"] > 0:
        print("Erro, não é possível excluir uma equipe que já participou de partidas!")
        return

    confirmacao = input("Confirma a exclusão da equipe? (S/N): ").strip().upper()
    if confirmacao == "S":
        listaEquipes.pop(indice)
        listaNomeEquipes.pop(indice)
        listaCidadesEquipes.pop(indice)
        listaTreinadores.pop(indice)
        listaIndicadores.pop(indice)
        print("Equipe excluída com sucesso!")
    else:
        print("Exclusão cancelada.")


def construir_matrizes():
    tamanho = len(listaEquipes)
    matrizGolsMarcados = [[-1 for j in range(tamanho)] for i in range(tamanho)]
    matrizGolsSofridos = [[-1 for j in range(tamanho)] for i in range(tamanho)]

    for partida in listaPartidas:
        indiceCasa = listaEquipes.index(partida["mandante"])
        indiceVisitante = listaEquipes.index(partida["visitante"])
        matrizGolsMarcados[indiceCasa][indiceVisitante] = partida["gols_mandante"]
        matrizGolsSofridos[indiceCasa][indiceVisitante] = partida["gols_visitante"]

    return matrizGolsMarcados, matrizGolsSofridos


def visualizar_matriz():
    print("\n|Matriz de confrontos|")
    if not listaEquipes:
        print("Não existem equipes cadastradas.")
        return

    matrizGolsMarcados, matrizGolsSofridos = construir_matrizes()

    print("\nGols marcados pelo mandante")
    print("Mandante/Visitante", *listaEquipes, sep="\t")
    for i in range(len(listaEquipes)):
        print(listaEquipes[i], *matrizGolsMarcados[i], sep="\t")

    print("\nGols sofridos pelo mandante")
    print("Mandante/Visitante", *listaEquipes, sep="\t")
    for i in range(len(listaEquipes)):
        print(listaEquipes[i], *matrizGolsSofridos[i], sep="\t")


def calcular_aproveitamento(indice):
    indicadores = listaIndicadores[indice]
    if indicadores["PJ"] == 0:
        return 0
    return indicadores["PTS"] / (indicadores["PJ"] * 3) * 100


def analisar_estatisticas():
    print("\n|Análise estatística|")
    if not listaPartidas:
        print("Ainda não existem partidas para análise.")
        return

    totalGols = sum(
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in listaPartidas
    )
    mediaGols = totalGols / len(listaPartidas)
    empates = sum(
        1 for partida in listaPartidas
        if partida["gols_mandante"] == partida["gols_visitante"]
    )
    percentualEmpates = empates / len(listaPartidas) * 100

    print(f"Média de gols por partida: {mediaGols:.2f}")
    print(f"Total de gols: {totalGols}")
    print(f"Percentual de empates: {percentualEmpates:.2f}%")

    maiorDiferenca = max(
        abs(partida["gols_mandante"] - partida["gols_visitante"])
        for partida in listaPartidas
    )
    partidasGoleada = [
        partida for partida in listaPartidas
        if abs(partida["gols_mandante"] - partida["gols_visitante"]) == maiorDiferenca
    ]
    partidasGoleada.sort(key=lambda partida: partida["codigo"])
    partidaGoleada = partidasGoleada[0]
    indiceCasa = listaEquipes.index(partidaGoleada["mandante"])
    indiceVisitante = listaEquipes.index(partidaGoleada["visitante"])
    print(
        f"Maior goleada: {listaNomeEquipes[indiceCasa]} "
        f"{partidaGoleada['gols_mandante']} x {partidaGoleada['gols_visitante']} "
        f"{listaNomeEquipes[indiceVisitante]} (diferença de {maiorDiferenca})"
    )

    equipesAtivas = [i for i in range(len(listaEquipes)) if listaIndicadores[i]["PJ"] > 0]
    if not equipesAtivas:
        print("Não há equipes com partidas para comparar.")
        return

    maiorAtaque = max(listaIndicadores[i]["GP"] for i in equipesAtivas)
    melhoresAtaques = [i for i in equipesAtivas if listaIndicadores[i]["GP"] == maiorAtaque]
    melhorAtaque = sorted(melhoresAtaques, key=lambda i: listaNomeEquipes[i].lower())[0]

    mediaGolsSofridos = {
        i: listaIndicadores[i]["GC"] / listaIndicadores[i]["PJ"]
        for i in equipesAtivas
    }
    menorMediaSofrida = min(mediaGolsSofridos.values())
    melhoresDefesas = [i for i in equipesAtivas if mediaGolsSofridos[i] == menorMediaSofrida]
    melhorDefesa = sorted(melhoresDefesas, key=lambda i: listaNomeEquipes[i].lower())[0]

    maiorSaldo = max(listaIndicadores[i]["SG"] for i in equipesAtivas)
    if maiorSaldo > 0:
        melhoresSaldos = [i for i in equipesAtivas if listaIndicadores[i]["SG"] == maiorSaldo]
        melhorSaldo = sorted(melhoresSaldos, key=lambda i: listaNomeEquipes[i].lower())[0]
        print(f"Maior saldo de gols positivo: {listaNomeEquipes[melhorSaldo]} ({maiorSaldo:+})")
    else:
        print("Nenhuma equipe possui saldo de gols positivo.")

    maiorAproveitamento = max(calcular_aproveitamento(i) for i in equipesAtivas)
    melhoresAproveitamentos = [
        i for i in equipesAtivas if calcular_aproveitamento(i) == maiorAproveitamento
    ]
    melhorAproveitamento = sorted(
        melhoresAproveitamentos, key=lambda i: listaNomeEquipes[i].lower()
    )[0]

    print(f"Melhor ataque: {listaNomeEquipes[melhorAtaque]} ({maiorAtaque} gols)")
    print(
        f"Melhor defesa: {listaNomeEquipes[melhorDefesa]} "
        f"({mediaGolsSofridos[melhorDefesa]:.2f} gols sofridos por partida)"
    )
    print(
        f"Maior aproveitamento: {listaNomeEquipes[melhorAproveitamento]} "
        f"({maiorAproveitamento:.2f}%)"
    )


def ranking_aproveitamento():
    print("\n|Ranking de aproveitamento|")
    ranking = []

    for i in range(len(listaEquipes)):
        if listaIndicadores[i]["PJ"] > 0:
            ranking.append((
                i, calcular_aproveitamento(i), listaIndicadores[i]["V"],
                listaIndicadores[i]["SG"]
            ))

    if not ranking:
        print("Não existem equipes com partidas para o ranking.")
        return

    ranking.sort(key=lambda equipe: listaNomeEquipes[equipe[0]].lower())
    ranking.sort(
        key=lambda equipe: (equipe[1], equipe[2], equipe[3]),
        reverse=True
    )

    print("Pos. | Código | Equipe | PJ | PTS | Aproveitamento")
    for posicao, equipe in enumerate(ranking, start=1):
        indice = equipe[0]
        indicadores = listaIndicadores[indice]
        print(
            f"{posicao} | {listaEquipes[indice]} | {listaNomeEquipes[indice]} | "
            f"{indicadores['PJ']} | {indicadores['PTS']} | {equipe[1]:.2f}%"
        )


def buscar_equipe_recursivo(listaEquipes, codigo, indice):
    if indice >= len(listaEquipes):
        return None
    if listaEquipes[indice] == codigo:
        return listaEquipes[indice]
    return buscar_equipe_recursivo(listaEquipes, codigo, indice + 1)


def realizar_busca_recursiva():
    codigoBusca = input("Informe o código da equipe que deseja buscar: ").strip()
    resultadoRecursivo = buscar_equipe_recursivo(listaEquipes, codigoBusca, 0)
    if codigoBusca in listaEquipes:
        resultadoConvencional = listaEquipes[listaEquipes.index(codigoBusca)]
    else:
        resultadoConvencional = None

    print(f"Resultado da busca recursiva: {resultadoRecursivo}")
    print(f"Resultado da busca convencional: {resultadoConvencional}")
    if resultadoRecursivo == resultadoConvencional:
        print("Os resultados das buscas são iguais.")
    else:
        print("Os resultados das buscas são diferentes.")


def somar_gols_recursivo(listaGols, indice=0):
    if indice >= len(listaGols):
        return 0
    return listaGols[indice] + somar_gols_recursivo(listaGols, indice + 1)


def calcular_gols_por_recursao():
    listaGols = [
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in listaPartidas
    ]
    totalConvencional = sum(listaGols)
    totalRecursivo = somar_gols_recursivo(listaGols)

    print(f"Total de gols pelo cálculo convencional: {totalConvencional}")
    print(f"Total de gols pelo cálculo recursivo: {totalRecursivo}")
    if totalConvencional == totalRecursivo:
        print("Os resultados são iguais.")
    else:
        print("Os resultados são diferentes.")


def obter_lider_classificacao():
    if not listaEquipes:
        return None

    ranking = []
    for i in range(len(listaEquipes)):
        ranking.append((
            i, listaIndicadores[i]["PTS"], listaIndicadores[i]["V"],
            listaIndicadores[i]["SG"], listaIndicadores[i]["GP"]
        ))

    ranking.sort(key=lambda equipe: listaNomeEquipes[equipe[0]].lower())
    ranking.sort(
        key=lambda equipe: (equipe[1], equipe[2], equipe[3], equipe[4]),
        reverse=True
    )
    return ranking[0][0]


def obter_melhor_equipe(chave, maior=True):
    equipesAtivas = [i for i in range(len(listaEquipes)) if listaIndicadores[i]["PJ"] > 0]
    if not equipesAtivas:
        return None

    if maior:
        valorExtremo = max(chave(i) for i in equipesAtivas)
    else:
        valorExtremo = min(chave(i) for i in equipesAtivas)

    equipesEmpatadas = [i for i in equipesAtivas if chave(i) == valorExtremo]
    return sorted(equipesEmpatadas, key=lambda i: listaNomeEquipes[i].lower())[0]


def gerar_relatorio_consolidado():
    print("\n|Relatório gerencial consolidado|")
    totalEquipes = len(listaEquipes)
    totalPartidas = len(listaPartidas)
    totalGols = sum(
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in listaPartidas
    )

    print(f"Quantidade total de equipes cadastradas: {totalEquipes}")
    print(f"Quantidade total de partidas realizadas: {totalPartidas}")
    print(f"Quantidade total de gols marcados: {totalGols}")

    if not listaPartidas:
        print("Não há dados suficientes para calcular a média de gols.")
        print("Vitórias dos mandantes: 0")
        print("Vitórias dos visitantes: 0")
        print("Empates: 0")
        print("Não há dados suficientes para determinar os destaques do campeonato.")
        return

    mediaGols = totalGols / totalPartidas
    vitoriasMandantes = sum(
        1 for partida in listaPartidas
        if partida["gols_mandante"] > partida["gols_visitante"]
    )
    vitoriasVisitantes = sum(
        1 for partida in listaPartidas
        if partida["gols_visitante"] > partida["gols_mandante"]
    )
    empates = sum(
        1 for partida in listaPartidas
        if partida["gols_mandante"] == partida["gols_visitante"]
    )

    print(f"Média de gols por partida: {mediaGols:.2f}")
    print(f"Vitórias dos mandantes: {vitoriasMandantes}")
    print(f"Vitórias dos visitantes: {vitoriasVisitantes}")
    print(f"Empates: {empates}")

    lider = obter_lider_classificacao()
    melhorAtaque = obter_melhor_equipe(lambda i: listaIndicadores[i]["GP"])
    melhorDefesa = obter_melhor_equipe(
        lambda i: listaIndicadores[i]["GC"] / listaIndicadores[i]["PJ"], False
    )
    melhorAproveitamento = obter_melhor_equipe(calcular_aproveitamento)

    if lider is not None and listaIndicadores[lider]["PJ"] > 0:
        print(f"Equipe líder da classificação: {listaNomeEquipes[lider]}")
    else:
        print("Não há líder definido, pois nenhuma equipe disputou partidas.")

    if melhorAtaque is not None:
        print(f"Equipe com melhor ataque: {listaNomeEquipes[melhorAtaque]}")
    else:
        print("Não há dados suficientes para determinar o melhor ataque.")

    if melhorDefesa is not None:
        print(f"Equipe com melhor defesa: {listaNomeEquipes[melhorDefesa]}")
    else:
        print("Não há dados suficientes para determinar a melhor defesa.")

    if melhorAproveitamento is not None:
        print(
            f"Equipe com maior aproveitamento: {listaNomeEquipes[melhorAproveitamento]} "
            f"({calcular_aproveitamento(melhorAproveitamento):.2f}%)"
        )
    else:
        print("Não há dados suficientes para determinar o maior aproveitamento.")

    maiorTotalGols = max(
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in listaPartidas
    )
    partidasMaisGols = [
        partida for partida in listaPartidas
        if partida["gols_mandante"] + partida["gols_visitante"] == maiorTotalGols
    ]
    partidasMaisGols.sort(key=lambda partida: partida["codigo"])
    partidaMaisGols = partidasMaisGols[0]

    maiorDiferenca = max(
        abs(partida["gols_mandante"] - partida["gols_visitante"])
        for partida in listaPartidas
    )
    partidasMaiorDiferenca = [
        partida for partida in listaPartidas
        if abs(partida["gols_mandante"] - partida["gols_visitante"]) == maiorDiferenca
    ]
    partidasMaiorDiferenca.sort(key=lambda partida: partida["codigo"])
    partidaMaiorDiferenca = partidasMaiorDiferenca[0]

    print(
        f"Partida com maior quantidade de gols: {partidaMaisGols['codigo']} "
        f"({partidaMaisGols['gols_mandante']} x {partidaMaisGols['gols_visitante']})"
    )
    print(
        f"Partida com maior diferença de gols: {partidaMaiorDiferenca['codigo']} "
        f"({partidaMaiorDiferenca['gols_mandante']} x "
        f"{partidaMaiorDiferenca['gols_visitante']})"
    )


while True:
    exibir_menu()
    try:
        resposta = int(input("Informe a opção desejada: "))
    except ValueError:
        print("Erro, informe uma opção usando números inteiros!")
        continue

    if resposta < 0 or resposta > 15:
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
        case 8:
            alterarCadastro()
        case 9:
            excluir_equipe()
        case 10:
            visualizar_matriz()
        case 11:
            analisar_estatisticas()
        case 12:
            ranking_aproveitamento()
        case 13:
            realizar_busca_recursiva()
        case 14:
            calcular_gols_por_recursao()
        case 15:
            gerar_relatorio_consolidado()
