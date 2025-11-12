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
    
    def iniciar_sessao(self) -> str:
        """
        Inicia uma nova sessão de logging com timestamp.
        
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
            f.write("LOG DE ANÁLISE DE PERFORMANCE - ALGORITMO DE PERMUTAÇÃO COM BACKTRACKING\n")
            f.write("="*80 + "\n")
            f.write(f"Data/Hora de início: {self.timestamp_inicio.strftime('%d/%m/%Y %H:%M:%S')}\n")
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