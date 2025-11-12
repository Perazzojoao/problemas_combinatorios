def permutar_backtracking(elementos):
    """
    Gera todas as permutações de uma lista de elementos usando Backtracking.
    
    Args:
        elementos (list): A lista de elementos para permutar.
    
    Returns:
        list: Uma lista de todas as permutações.
    """
    # Lista para armazenar todas as permutações finais.
    solucoes = [] 

    def backtrack(solucao_parcial, elementos_restantes):
        """
        Função recursiva de Backtracking.
        
        Args:
            solucao_parcial (list): A permutação construída até o momento.
            elementos_restantes (list): Os elementos que ainda precisam ser adicionados.
        """
        # 1. Condição de parada (Solução Completa)
        # Se não houverem mais elementos restantes, a solução parcial está completa.
        if not elementos_restantes:
            solucoes.append(list(solucao_parcial))
            return

        # 2. Explorar Opções (Iterar sobre Candidatos)
        # Tenta colocar cada elemento restante na próxima posição.
        for i in range(len(elementos_restantes)):
            # Escolhe o próximo elemento (o 'candidato')
            candidato = elementos_restantes[i]
            
            # *Ação (Fazer a escolha)*
            # Adiciona o candidato à solução parcial.
            solucao_parcial.append(candidato)
            
            # Remove o candidato da lista de restantes para evitar repetição (Restrição).
            novos_restantes = elementos_restantes[:i] + elementos_restantes[i+1:]
            
            # *Chamada Recursiva (Branch)*
            # Prossegue para o próximo nível de escolha.
            backtrack(solucao_parcial, novos_restantes)
            
            # *Desfazer a Ação (Backtrack)*
            # Remove o elemento recém-adicionado para que a próxima iteração
            # (o próximo 'for') possa tentar outro candidato na mesma posição.
            solucao_parcial.pop()

    # Inicia a recursão com uma solução parcial vazia e todos os elementos originais.
    backtrack([], elementos)
    return solucoes
