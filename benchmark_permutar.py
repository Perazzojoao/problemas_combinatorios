#!/usr/bin/env python3
"""
Análise de Performance da Função permutar_backtracking

Este script mede o tempo de execução da função permutar_backtracking
do módulo problem_combinatorios.py para diferentes tamanhos de entrada.
Os resultados são apresentados com estatísticas consolidadas e salvos em log.
"""

import time
import statistics
from problem_combinatorios import permutar_backtracking
from util.logger import criar_logger_benchmark


def medir_tempo_execucao(n, num_execucoes=10):
    """
    Mede o tempo de execução da função permutar_backtracking.
    
    Args:
        n (int): Tamanho da lista a ser permutada
        num_execucoes (int): Número de execuções para calcular estatísticas
    
    Returns:
        dict: Dicionário com estatísticas dos tempos de execução
    """
    lista = list(range(1, n + 1))
    tempos = []
    num_permutacoes = 0
    
    print(f"Executando {num_execucoes} testes para lista de tamanho {n}...")
    
    for i in range(num_execucoes):
        tempo_inicio = time.perf_counter()
        resultado = permutar_backtracking(lista)
        tempo_fim = time.perf_counter()
        
        # Armazena o número de permutações na primeira execução
        if i == 0:
            num_permutacoes = len(resultado)
        
        tempo_execucao = tempo_fim - tempo_inicio
        tempos.append(tempo_execucao)
        
        # Mostra progresso sem mostrar todos os resultados
        if (i + 1) % max(1, num_execucoes // 4) == 0:
            print(f"  Progresso: {i + 1}/{num_execucoes} execuções concluídas")
    
    # Calcula estatísticas
    estatisticas = {
        'tamanho_entrada': n,
        'num_permutacoes': num_permutacoes,
        'tempo_medio': statistics.mean(tempos),
        'tempo_minimo': min(tempos),
        'tempo_maximo': max(tempos),
        'desvio_padrao': statistics.stdev(tempos) if len(tempos) > 1 else 0,
        'num_execucoes': num_execucoes
    }
    
    return estatisticas


def apresentar_resultados(estatisticas_lista, logger=None):
    """
    Apresenta os resultados de forma organizada e clara.
    
    Args:
        estatisticas_lista (list): Lista com estatísticas de cada tamanho testado
        logger: Logger para registrar os resultados
    """
    print("\n" + "="*80)
    print("ANÁLISE DE PERFORMANCE - ALGORITMO DE PERMUTAÇÃO COM BACKTRACKING")
    print("="*80)
    
    print(f"\nData da análise: {time.strftime('%d/%m/%Y %H:%M:%S')}")
    print("Algoritmo: permutar_backtracking")
    print("Complexidade teórica: O(n! × n)")
    
    print("\n" + "-"*80)
    print("RESULTADOS DETALHADOS")
    print("-"*80)
    
    for stats in estatisticas_lista:
        print(f"\nTamanho da entrada: {stats['tamanho_entrada']} elementos")
        print(f"Número de permutações geradas: {stats['num_permutacoes']:,}")
        print(f"Número de execuções realizadas: {stats['num_execucoes']}")
        print(f"Tempo médio de execução: {stats['tempo_medio']:.6f} segundos")
        print(f"Tempo mínimo: {stats['tempo_minimo']:.6f} segundos")
        print(f"Tempo máximo: {stats['tempo_maximo']:.6f} segundos")
        if stats['desvio_padrao'] > 0:
            print(f"Desvio padrão: {stats['desvio_padrao']:.6f} segundos")
        print("-" * 50)
    
    # Tabela resumo
    print("\nTABELA RESUMO")
    print("-" * 80)
    print(f"{'Tamanho':<8} {'Permutações':<12} {'Tempo Médio (s)':<15} {'Tempo Min (s)':<14} {'Tempo Max (s)':<14}")
    print("-" * 80)
    
    for stats in estatisticas_lista:
        print(f"{stats['tamanho_entrada']:<8} "
              f"{stats['num_permutacoes']:<12,} "
              f"{stats['tempo_medio']:<15.6f} "
              f"{stats['tempo_minimo']:<14.6f} "
              f"{stats['tempo_maximo']:<14.6f}")
    
    # Análise de crescimento
    if len(estatisticas_lista) > 1:
        print("\nANÁLISE DE CRESCIMENTO")
        print("-" * 80)
        for i in range(1, len(estatisticas_lista)):
            atual = estatisticas_lista[i]
            anterior = estatisticas_lista[i-1]
            
            fator_crescimento = atual['tempo_medio'] / anterior['tempo_medio']
            fator_teorico = atual['tamanho_entrada'] / anterior['tamanho_entrada']
            
            print(f"De {anterior['tamanho_entrada']} para {atual['tamanho_entrada']} elementos:")
            print(f"  Fator de crescimento observado: {fator_crescimento:.2f}x")
            print(f"  Fator teórico esperado: ~{atual['tamanho_entrada']:.0f}x (aproximadamente n)")
    
    # Registra o resumo final no log se disponível
    if logger:
        logger.log_resumo_final(estatisticas_lista)
    

def main():
    """Função principal que executa a análise de performance."""
    print("INICIANDO ANÁLISE DE PERFORMANCE")
    print("Algoritmo: Permutação com Backtracking")
    
    # Configurações do teste
    tamanhos_teste = [5, 8, 10]  # Ajuste conforme necessário
    num_execucoes = 10  # Número de execuções para cada tamanho
    
    print(f"Tamanhos a serem testados: {tamanhos_teste}")
    print(f"Execuções por tamanho: {num_execucoes}")
    
    # Inicializa o logger
    logger = criar_logger_benchmark()
    log_filepath = logger.iniciar_sessao()
    print(f"Log será salvo em: {log_filepath}")
    
    # Registra a configuração no log
    logger.log_configuracao(tamanhos_teste, num_execucoes)
    
    print("\nIniciando testes...\n")
    
    resultados = []
    
    try:
        for tamanho in tamanhos_teste:
            print(f"\n{'='*60}")
            print(f"TESTANDO TAMANHO {tamanho}")
            print('='*60)
            
            try:
                stats = medir_tempo_execucao(tamanho, num_execucoes)
                resultados.append(stats)
                
                # Registra resultado individual no log
                logger.log_resultado_tamanho(stats)
                
                print(f"✓ Teste para tamanho {tamanho} concluído")
                print(f"  Tempo médio: {stats['tempo_medio']:.6f}s")
                
            except Exception as e:
                print(f"✗ Erro ao testar tamanho {tamanho}: {e}")
                continue
        
        # Apresenta resultados finais
        if resultados:
            apresentar_resultados(resultados, logger)
        else:
            print("Nenhum resultado foi coletado com sucesso.")
    
    finally:
        # Finaliza o log sempre, mesmo se houver erro
        logger.finalizar_sessao()


if __name__ == '__main__':
    main()
