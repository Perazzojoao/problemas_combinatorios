#!/usr/bin/env python3
"""
Análise de Performance Comparativa - Funções permutar_backtracking

Este script mede o tempo de execução das funções permutar_backtracking
das versões ORIGINAL e OTIMIZADA para diferentes tamanhos de entrada.
Os resultados são apresentados com estatísticas consolidadas e comparações.
"""

import time
import statistics
from problem_combinatorios import permutar_backtracking as permutar_original
from problem_combinatorios_otimizado import permutar_backtracking as permutar_otimizado
from util.logger import criar_logger_benchmark


def medir_tempo_execucao(funcao_permutar, nome_versao, n, num_execucoes=10):
    """
    Mede o tempo de execução de uma função de permutação.
    
    Args:
        funcao_permutar (callable): A função de permutação a ser testada
        nome_versao (str): Nome da versão (para log)
        n (int): Tamanho da lista a ser permutada
        num_execucoes (int): Número de execuções para calcular estatísticas
    
    Returns:
        dict: Dicionário com estatísticas dos tempos de execução
    """
    lista = list(range(1, n + 1))
    tempos = []
    num_permutacoes = 0
    
    print(f"  [{nome_versao}] Executando {num_execucoes} testes...")
    
    for i in range(num_execucoes):
        tempo_inicio = time.perf_counter()
        resultado = funcao_permutar(lista)
        tempo_fim = time.perf_counter()
        
        # Armazena o número de permutações na primeira execução
        if i == 0:
            num_permutacoes = len(resultado)
        
        tempo_execucao = tempo_fim - tempo_inicio
        tempos.append(tempo_execucao)
        
        # Mostra progresso sem mostrar todos os resultados
        if (i + 1) % max(1, num_execucoes // 4) == 0:
            print(f"    Progresso: {i + 1}/{num_execucoes} execuções concluídas")
    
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
    
    print(f"    ✓ Tempo médio: {estatisticas['tempo_medio']:.6f}s")
    
    return estatisticas


def comparar_versoes(n, num_execucoes=10):
    """
    Executa benchmark de ambas as versões e retorna resultados comparativos.
    
    Args:
        n (int): Tamanho da lista a ser permutada
        num_execucoes (int): Número de execuções para calcular estatísticas
    
    Returns:
        dict: Dicionário com resultados comparativos
    """
    # Mede versão original
    stats_original = medir_tempo_execucao(permutar_original, "ORIGINAL", n, num_execucoes)
    
    # Mede versão otimizada
    stats_otimizada = medir_tempo_execucao(permutar_otimizado, "OTIMIZADO", n, num_execucoes)
    
    # Calcula métricas de comparação
    speedup = stats_original['tempo_medio'] / stats_otimizada['tempo_medio']
    melhoria_percentual = ((stats_original['tempo_medio'] - stats_otimizada['tempo_medio']) / stats_original['tempo_medio']) * 100
    reducao_tempo = stats_original['tempo_medio'] - stats_otimizada['tempo_medio']
    
    resultado_comparativo = {
        'tamanho_entrada': n,
        'original': stats_original,
        'otimizado': stats_otimizada,
        'comparacao': {
            'speedup': speedup,
            'melhoria_percentual': melhoria_percentual,
            'reducao_tempo': reducao_tempo
        }
    }
    
    return resultado_comparativo


def apresentar_resultados_comparativos(resultados_comparativos, logger=None):
    """
    Apresenta os resultados comparativos de forma organizada e clara.
    
    Args:
        resultados_comparativos (list): Lista com resultados comparativos
        logger: Logger para registrar os resultados
    """
    print("\n" + "="*80)
    print("ANÁLISE COMPARATIVA DE PERFORMANCE")
    print("ALGORITMO DE PERMUTAÇÃO: ORIGINAL vs OTIMIZADO")
    print("="*80)
    
    print(f"\nData da análise: {time.strftime('%d/%m/%Y %H:%M:%S')}")
    print("Algoritmo Original: permutar_backtracking (problem_combinatorios.py)")
    print("Algoritmo Otimizado: permutar_backtracking (problem_combinatorios_otimizado.py)")
    print("Complexidade teórica: O(n! × n)")
    
    print("\n" + "-"*80)
    print("RESULTADOS COMPARATIVOS DETALHADOS")
    print("-"*80)
    
    for resultado in resultados_comparativos:
        tamanho = resultado['tamanho_entrada']
        original = resultado['original']
        otimizado = resultado['otimizado']
        comp = resultado['comparacao']
        
        print(f"\n{'='*60}")
        print(f"TAMANHO DA ENTRADA: {tamanho} elementos")
        print(f"Número de permutações: {original['num_permutacoes']:,}")
        print('='*60)
        
        print("\nVERSÃO ORIGINAL:")
        print(f"  Tempo médio: {original['tempo_medio']:.6f}s")
        print(f"  Tempo mínimo: {original['tempo_minimo']:.6f}s")
        print(f"  Tempo máximo: {original['tempo_maximo']:.6f}s")
        
        print("\nVERSÃO OTIMIZADA:")
        print(f"  Tempo médio: {otimizado['tempo_medio']:.6f}s")
        print(f"  Tempo mínimo: {otimizado['tempo_minimo']:.6f}s")
        print(f"  Tempo máximo: {otimizado['tempo_maximo']:.6f}s")
        
        print("\nCOMPARAÇÃO:")
        print(f"  ⚡ Speedup: {comp['speedup']:.2f}x mais rápido")
        print(f"  📈 Melhoria: {comp['melhoria_percentual']:.2f}%")
        print(f"  ⏱️  Redução de tempo: {comp['reducao_tempo']:.6f}s")
        print("-" * 60)
    
    # Tabela comparativa resumo
    print("\nTABELA COMPARATIVA - RESUMO")
    print("="*80)
    print(f"{'Tamanho':<8} {'Original (s)':<15} {'Otimizado (s)':<15} {'Speedup':<12} {'Melhoria (%)':<15}")
    print("-"*80)
    
    for resultado in resultados_comparativos:
        original = resultado['original']
        otimizado = resultado['otimizado']
        comp = resultado['comparacao']
        print(f"{resultado['tamanho_entrada']:<8} "
              f"{original['tempo_medio']:<15.6f} "
              f"{otimizado['tempo_medio']:<15.6f} "
              f"{comp['speedup']:<12.2f} "
              f"{comp['melhoria_percentual']:<15.2f}")
    
    # Análise geral
    print("\nANÁLISE GERAL")
    print("="*80)
    speedup_medio = sum(r['comparacao']['speedup'] for r in resultados_comparativos) / len(resultados_comparativos)
    melhoria_media = sum(r['comparacao']['melhoria_percentual'] for r in resultados_comparativos) / len(resultados_comparativos)
    
    print(f"📊 Speedup médio: {speedup_medio:.2f}x")
    print(f"📊 Melhoria média: {melhoria_media:.2f}%")
    print(f"🏆 Melhor speedup: {max(r['comparacao']['speedup'] for r in resultados_comparativos):.2f}x "
          f"(tamanho {max(resultados_comparativos, key=lambda r: r['comparacao']['speedup'])['tamanho_entrada']})")
    print(f"📉 Pior speedup: {min(r['comparacao']['speedup'] for r in resultados_comparativos):.2f}x "
          f"(tamanho {min(resultados_comparativos, key=lambda r: r['comparacao']['speedup'])['tamanho_entrada']})")
    
    # Registra o resumo final no log se disponível
    if logger:
        logger.log_resumo_comparativo(resultados_comparativos)
    

def main():
    """Função principal que executa a análise comparativa de performance."""
    print("INICIANDO ANÁLISE COMPARATIVA DE PERFORMANCE")
    print("Algoritmo: Permutação com Backtracking (Original vs Otimizado)")
    
    # Configurações do teste
    tamanhos_teste = [5, 8, 10]  # Ajuste conforme necessário
    num_execucoes = 10  # Número de execuções para cada tamanho
    
    print(f"Tamanhos a serem testados: {tamanhos_teste}")
    print(f"Execuções por tamanho (cada versão): {num_execucoes}")
    
    # Inicializa o logger
    logger = criar_logger_benchmark()
    log_filepath = logger.iniciar_sessao(comparativo=True)
    print(f"Log será salvo em: {log_filepath}")
    
    # Registra a configuração no log
    logger.log_configuracao(tamanhos_teste, num_execucoes)
    
    print("\nIniciando testes comparativos...\n")
    
    resultados_comparativos = []
    
    try:
        for tamanho in tamanhos_teste:
            print(f"\n{'='*70}")
            print(f"TESTANDO TAMANHO {tamanho} - COMPARAÇÃO ORIGINAL vs OTIMIZADO")
            print('='*70)
            
            try:
                resultado_comp = comparar_versoes(tamanho, num_execucoes)
                resultados_comparativos.append(resultado_comp)
                
                # Registra resultado comparativo individual no log
                logger.log_resultado_comparativo(resultado_comp)
                
                comp = resultado_comp['comparacao']
                print(f"\n✓ Teste comparativo para tamanho {tamanho} concluído")
                print(f"  📊 Speedup: {comp['speedup']:.2f}x | Melhoria: {comp['melhoria_percentual']:.2f}%")
                
            except Exception as e:
                print(f"✗ Erro ao testar tamanho {tamanho}: {e}")
                import traceback
                traceback.print_exc()
                continue
        
        # Apresenta resultados finais comparativos
        if resultados_comparativos:
            apresentar_resultados_comparativos(resultados_comparativos, logger)
        else:
            print("Nenhum resultado foi coletado com sucesso.")
    
    finally:
        # Finaliza o log sempre, mesmo se houver erro
        logger.finalizar_sessao()


if __name__ == '__main__':
    main()
