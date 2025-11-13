#!/usr/bin/env python3
"""
Módulo de logging para análise de performance

Este módulo fornece funcionalidades para registrar resultados de benchmarks
em arquivos de log organizados com timestamp.
"""

import os
import time
from datetime import datetime
from typing import List, Dict, Any, Optional


class BenchmarkLogger:
    """
    Classe responsável por gerar logs dos resultados de benchmark.
    """
    
    def __init__(self, results_dir: Optional[str] = None):
        """
        Inicializa o logger de benchmark.
        
        Args:
            results_dir (str): Diretório onde os logs serão salvos.
                              Por padrão usa 'complexidade/results'
        """
        if results_dir is None:
            # Determina o diretório base do projeto
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_dir = os.path.dirname(current_dir)
            results_dir = os.path.join(project_dir, 'results')
        
        self.results_dir = results_dir
        self.timestamp_inicio: Optional[datetime] = None
        self.log_filepath: Optional[str] = None
        
        # Garante que o diretório de resultados existe
        os.makedirs(self.results_dir, exist_ok=True)
    
    def iniciar_sessao(self, comparativo: bool = False) -> str:
        """
        Inicia uma nova sessão de logging com timestamp.
        
        Args:
            comparativo (bool): Se True, indica que será um log comparativo
        
        Returns:
            str: Caminho do arquivo de log criado
        """
        self.timestamp_inicio = datetime.now()
        timestamp_str = self.timestamp_inicio.strftime("%Y%m%d_%H%M%S")
        
        nome_arquivo = f"{timestamp_str}_benchmark_permutar.log"
        self.log_filepath = os.path.join(self.results_dir, nome_arquivo)
        
        # Cria o arquivo e escreve o cabeçalho
        with open(self.log_filepath, 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            if comparativo:
                f.write("LOG COMPARATIVO - ANÁLISE DE PERFORMANCE\n")
                f.write("ALGORITMO DE PERMUTAÇÃO: ORIGINAL vs OTIMIZADO\n")
            else:
                f.write("LOG DE ANÁLISE DE PERFORMANCE - ALGORITMO DE PERMUTAÇÃO COM BACKTRACKING\n")
            f.write("="*80 + "\n")
            f.write(f"Data/Hora de início: {self.timestamp_inicio.strftime('%d/%m/%Y %H:%M:%S')}\n")
            if comparativo:
                f.write(f"Algoritmo Original: permutar_backtracking (problem_combinatorios.py)\n")
                f.write(f"Algoritmo Otimizado: permutar_backtracking (problem_combinatorios_otimizado.py)\n")
            else:
                f.write(f"Algoritmo: permutar_backtracking\n")
            f.write(f"Complexidade teórica: O(n! × n)\n")
            f.write("="*80 + "\n\n")
        
        return self.log_filepath
    
    def log_configuracao(self, tamanhos_teste: List[int], num_execucoes: int):
        """
        Registra a configuração do teste no log.
        
        Args:
            tamanhos_teste (List[int]): Lista dos tamanhos testados
            num_execucoes (int): Número de execuções por tamanho
        """
        if not self.log_filepath:
            raise RuntimeError("Sessão de log não foi iniciada. Chame iniciar_sessao() primeiro.")
        
        with open(self.log_filepath, 'a', encoding='utf-8') as f:
            f.write("CONFIGURAÇÃO DO TESTE\n")
            f.write("-" * 40 + "\n")
            f.write(f"Tamanhos testados: {tamanhos_teste}\n")
            f.write(f"Execuções por tamanho: {num_execucoes}\n")
            f.write("-" * 40 + "\n\n")
    
    def log_resultado_tamanho(self, estatisticas: Dict[str, Any]):
        """
        Registra o resultado de um tamanho específico no log.
        
        Args:
            estatisticas (Dict[str, Any]): Dicionário com as estatísticas do teste
        """
        if not self.log_filepath:
            raise RuntimeError("Sessão de log não foi iniciada. Chame iniciar_sessao() primeiro.")
        
        with open(self.log_filepath, 'a', encoding='utf-8') as f:
            f.write(f"RESULTADO PARA TAMANHO {estatisticas['tamanho_entrada']}\n")
            f.write("-" * 40 + "\n")
            f.write(f"Tamanho da entrada: {estatisticas['tamanho_entrada']} elementos\n")
            f.write(f"Número de permutações: {estatisticas['num_permutacoes']:,}\n")
            f.write(f"Execuções realizadas: {estatisticas['num_execucoes']}\n")
            f.write(f"Tempo médio: {estatisticas['tempo_medio']:.6f} segundos\n")
            f.write(f"Tempo mínimo: {estatisticas['tempo_minimo']:.6f} segundos\n")
            f.write(f"Tempo máximo: {estatisticas['tempo_maximo']:.6f} segundos\n")
            if estatisticas['desvio_padrao'] > 0:
                f.write(f"Desvio padrão: {estatisticas['desvio_padrao']:.6f} segundos\n")
            f.write("-" * 40 + "\n\n")
    
    def log_resultado_comparativo(self, resultado_comparativo: Dict[str, Any]):
        """
        Registra o resultado comparativo de um tamanho específico no log.
        
        Args:
            resultado_comparativo (Dict): Dicionário com estatísticas de ambas as versões
        """
        if not self.log_filepath:
            raise RuntimeError("Sessão de log não foi iniciada. Chame iniciar_sessao() primeiro.")
        
        tamanho = resultado_comparativo['tamanho_entrada']
        original = resultado_comparativo['original']
        otimizado = resultado_comparativo['otimizado']
        comp = resultado_comparativo['comparacao']
        
        with open(self.log_filepath, 'a', encoding='utf-8') as f:
            f.write(f"RESULTADO COMPARATIVO - TAMANHO {tamanho}\n")
            f.write("="*80 + "\n")
            f.write(f"Tamanho da entrada: {tamanho} elementos\n")
            f.write(f"Número de permutações: {original['num_permutacoes']:,}\n")
            f.write(f"Execuções realizadas: {original['num_execucoes']}\n\n")
            
            # Resultados da versão original
            f.write("VERSÃO ORIGINAL:\n")
            f.write("-" * 40 + "\n")
            f.write(f"  Tempo médio: {original['tempo_medio']:.6f} segundos\n")
            f.write(f"  Tempo mínimo: {original['tempo_minimo']:.6f} segundos\n")
            f.write(f"  Tempo máximo: {original['tempo_maximo']:.6f} segundos\n")
            if original['desvio_padrao'] > 0:
                f.write(f"  Desvio padrão: {original['desvio_padrao']:.6f} segundos\n")
            f.write("\n")
            
            # Resultados da versão otimizada
            f.write("VERSÃO OTIMIZADA:\n")
            f.write("-" * 40 + "\n")
            f.write(f"  Tempo médio: {otimizado['tempo_medio']:.6f} segundos\n")
            f.write(f"  Tempo mínimo: {otimizado['tempo_minimo']:.6f} segundos\n")
            f.write(f"  Tempo máximo: {otimizado['tempo_maximo']:.6f} segundos\n")
            if otimizado['desvio_padrao'] > 0:
                f.write(f"  Desvio padrão: {otimizado['desvio_padrao']:.6f} segundos\n")
            f.write("\n")
            
            # Métricas de comparação
            f.write("MÉTRICAS DE COMPARAÇÃO:\n")
            f.write("-" * 40 + "\n")
            f.write(f"  Speedup: {comp['speedup']:.2f}x\n")
            f.write(f"  Melhoria: {comp['melhoria_percentual']:.2f}%\n")
            f.write(f"  Redução de tempo: {comp['reducao_tempo']:.6f} segundos\n")
            f.write("="*80 + "\n\n")
    
    def log_resumo_final(self, estatisticas_lista: List[Dict[str, Any]]):
        """
        Registra o resumo final com todas as estatísticas no log.
        
        Args:
            estatisticas_lista (List[Dict]): Lista com todas as estatísticas coletadas
        """
        if not self.log_filepath:
            raise RuntimeError("Sessão de log não foi iniciada. Chame iniciar_sessao() primeiro.")
        
        with open(self.log_filepath, 'a', encoding='utf-8') as f:
            f.write("RESUMO FINAL - TABELA CONSOLIDADA\n")
            f.write("="*80 + "\n")
            f.write(f"{'Tamanho':<8} {'Permutações':<12} {'Tempo Médio (s)':<15} {'Tempo Min (s)':<14} {'Tempo Max (s)':<14}\n")
            f.write("-"*80 + "\n")
            
            for stats in estatisticas_lista:
                f.write(f"{stats['tamanho_entrada']:<8} "
                       f"{stats['num_permutacoes']:<12,} "
                       f"{stats['tempo_medio']:<15.6f} "
                       f"{stats['tempo_minimo']:<14.6f} "
                       f"{stats['tempo_maximo']:<14.6f}\n")
            
            # Análise de crescimento
            if len(estatisticas_lista) > 1:
                f.write("\nANÁLISE DE CRESCIMENTO\n")
                f.write("-" * 80 + "\n")
                for i in range(1, len(estatisticas_lista)):
                    atual = estatisticas_lista[i]
                    anterior = estatisticas_lista[i-1]
                    
                    fator_crescimento = atual['tempo_medio'] / anterior['tempo_medio']
                    
                    f.write(f"De {anterior['tamanho_entrada']} para {atual['tamanho_entrada']} elementos:\n")
                    f.write(f"  Fator de crescimento observado: {fator_crescimento:.2f}x\n")
                    f.write(f"  Fator teórico esperado: ~{atual['tamanho_entrada']:.0f}x (aproximadamente n)\n\n")
    
    def log_resumo_comparativo(self, resultados_comparativos: List[Dict[str, Any]]):
        """
        Registra o resumo final comparativo com todas as estatísticas no log.
        
        Args:
            resultados_comparativos (List[Dict]): Lista com resultados comparativos
        """
        if not self.log_filepath:
            raise RuntimeError("Sessão de log não foi iniciada. Chame iniciar_sessao() primeiro.")
        
        with open(self.log_filepath, 'a', encoding='utf-8') as f:
            f.write("RESUMO COMPARATIVO - TABELA CONSOLIDADA\n")
            f.write("="*80 + "\n\n")
            
            # Tabela da versão original
            f.write("VERSÃO ORIGINAL:\n")
            f.write("-"*80 + "\n")
            f.write(f"{'Tamanho':<8} {'Permutações':<12} {'Tempo Médio (s)':<15} {'Tempo Min (s)':<14} {'Tempo Max (s)':<14}\n")
            f.write("-"*80 + "\n")
            for resultado in resultados_comparativos:
                stats = resultado['original']
                f.write(f"{stats['tamanho_entrada']:<8} "
                       f"{stats['num_permutacoes']:<12,} "
                       f"{stats['tempo_medio']:<15.6f} "
                       f"{stats['tempo_minimo']:<14.6f} "
                       f"{stats['tempo_maximo']:<14.6f}\n")
            f.write("\n")
            
            # Tabela da versão otimizada
            f.write("VERSÃO OTIMIZADA:\n")
            f.write("-"*80 + "\n")
            f.write(f"{'Tamanho':<8} {'Permutações':<12} {'Tempo Médio (s)':<15} {'Tempo Min (s)':<14} {'Tempo Max (s)':<14}\n")
            f.write("-"*80 + "\n")
            for resultado in resultados_comparativos:
                stats = resultado['otimizado']
                f.write(f"{stats['tamanho_entrada']:<8} "
                       f"{stats['num_permutacoes']:<12,} "
                       f"{stats['tempo_medio']:<15.6f} "
                       f"{stats['tempo_minimo']:<14.6f} "
                       f"{stats['tempo_maximo']:<14.6f}\n")
            f.write("\n")
            
            # Tabela de comparação
            f.write("COMPARAÇÃO DE PERFORMANCE:\n")
            f.write("-"*80 + "\n")
            f.write(f"{'Tamanho':<8} {'Speedup':<12} {'Melhoria (%)':<15} {'Tempo Original (s)':<20} {'Tempo Otimizado (s)':<20}\n")
            f.write("-"*80 + "\n")
            for resultado in resultados_comparativos:
                comp = resultado['comparacao']
                orig = resultado['original']
                otim = resultado['otimizado']
                f.write(f"{resultado['tamanho_entrada']:<8} "
                       f"{comp['speedup']:<12.2f} "
                       f"{comp['melhoria_percentual']:<15.2f} "
                       f"{orig['tempo_medio']:<20.6f} "
                       f"{otim['tempo_medio']:<20.6f}\n")
            f.write("\n")
            
            # Análise de melhoria média
            speedup_medio = sum(r['comparacao']['speedup'] for r in resultados_comparativos) / len(resultados_comparativos)
            melhoria_media = sum(r['comparacao']['melhoria_percentual'] for r in resultados_comparativos) / len(resultados_comparativos)
            
            f.write("ANÁLISE GERAL:\n")
            f.write("-"*80 + "\n")
            f.write(f"Speedup médio: {speedup_medio:.2f}x\n")
            f.write(f"Melhoria média: {melhoria_media:.2f}%\n")
            f.write(f"Melhor speedup: {max(r['comparacao']['speedup'] for r in resultados_comparativos):.2f}x "
                   f"(tamanho {max(resultados_comparativos, key=lambda r: r['comparacao']['speedup'])['tamanho_entrada']})\n")
            f.write(f"Pior speedup: {min(r['comparacao']['speedup'] for r in resultados_comparativos):.2f}x "
                   f"(tamanho {min(resultados_comparativos, key=lambda r: r['comparacao']['speedup'])['tamanho_entrada']})\n")
            f.write("\n")
    
    def finalizar_sessao(self):
        """
        Finaliza a sessão de logging adicionando informações de encerramento.
        """
        if not self.log_filepath or not self.timestamp_inicio:
            return
        
        timestamp_fim = datetime.now()
        duracao_total = timestamp_fim - self.timestamp_inicio
        
        with open(self.log_filepath, 'a', encoding='utf-8') as f:
            f.write("\n" + "="*80 + "\n")
            f.write("INFORMAÇÕES DE ENCERRAMENTO\n")
            f.write("="*80 + "\n")
            f.write(f"Data/Hora de término: {timestamp_fim.strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"Duração total da análise: {duracao_total.total_seconds():.2f} segundos\n")
            f.write("Análise concluída com sucesso!\n")
            f.write("="*80 + "\n")
        
        print(f"\nLog salvo em: {self.log_filepath}")


def criar_logger_benchmark(results_dir: Optional[str] = None) -> BenchmarkLogger:
    """
    Função de conveniência para criar um logger de benchmark.
    
    Args:
        results_dir (str): Diretório onde os logs serão salvos
    
    Returns:
        BenchmarkLogger: Instância do logger configurado
    """
    return BenchmarkLogger(results_dir)