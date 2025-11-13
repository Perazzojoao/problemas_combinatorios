import copy

def permutar_backtracking(elementos):
    solucoes = [] 

    def validar_sem_duplicatas(lista):
        for i in range(len(lista)):
            for j in range(i + 1, len(lista)):
                if lista[i] == lista[j]:
                    return False
        return True

    def backtrack(solucao_parcial, elementos_restantes):
        if not elementos_restantes:
            solucao_completa = copy.deepcopy(solucao_parcial)
            if validar_sem_duplicatas(solucao_completa) and len(solucao_completa) == len(elementos):
                solucoes.append(solucao_completa)
            return

        for i in range(len(elementos_restantes)):
            candidato = elementos_restantes[i]
            
            if candidato in solucao_parcial:
                continue
            
            solucao_parcial.append(candidato)
            novos_restantes = [elem for idx, elem in enumerate(elementos_restantes) if idx != i]
            novos_restantes_sorted = sorted(novos_restantes, key=lambda x: str(x))
            backtrack(solucao_parcial, novos_restantes_sorted)
            solucao_parcial.pop()

    backtrack([], elementos)
    return solucoes
