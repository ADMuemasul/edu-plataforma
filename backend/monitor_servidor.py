#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 MONITOR DE SERVIDOR EDU PLATAFORMA
Script para monitorar e reiniciar automaticamente o servidor Flask
quando detecta travamentos ou problemas de performance.

Funcionalidades:
- Monitora se o servidor está respondendo
- Detecta travamentos e reinicia automaticamente
- Logs detalhados de monitoramento
- Notificações de status
- Auto-recuperação em caso de falhas

Uso: python monitor_servidor.py
"""

import time
import requests
import subprocess
import signal
import sys
import os
import threading
from datetime import datetime
import json

class MonitorServidor:
    def __init__(self):
        self.servidor_url = "http://localhost:5000/health"
        self.intervalo_check = 30  # segundos
        self.max_tentativas = 3
        self.timeout_request = 10  # segundos
        self.servidor_process = None
        self.running = True
        self.tentativas_falha = 0
        self.ultimo_check = None
        self.log_file = "monitor_servidor.log"
        
        # Configurações de performance
        self.tempo_max_resposta = 5  # segundos
        self.memoria_max = 80  # percentual
        
        print("🚀 MONITOR DE SERVIDOR EDU PLATAFORMA INICIADO")
        print("="*60)
        print(f"📡 URL Monitorada: {self.servidor_url}")
        print(f"⏱️  Intervalo de Check: {self.intervalo_check}s")
        print(f"🔄 Max Tentativas: {self.max_tentativas}")
        print(f"⏰ Timeout: {self.timeout_request}s")
        print("="*60)
        
        # Configurar handler para Ctrl+C
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def log(self, mensagem, nivel="INFO"):
        """Registra log com timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{nivel}] {mensagem}"
        
        # Log no console
        print(log_entry)
        
        # Log no arquivo
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_entry + "\n")
        except Exception as e:
            print(f"Erro ao escrever log: {e}")
    
    def signal_handler(self, signum, frame):
        """Handler para sinais de interrupção"""
        self.log("🛑 Sinal de interrupção recebido. Parando monitor...", "WARN")
        self.running = False
        self.parar_servidor()
        sys.exit(0)
    
    def verificar_servidor(self):
        """Verifica se o servidor está respondendo"""
        try:
            inicio = time.time()
            response = requests.get(
                self.servidor_url, 
                timeout=self.timeout_request,
                headers={'User-Agent': 'MonitorServidor/1.0'}
            )
            tempo_resposta = time.time() - inicio
            
            if response.status_code == 200:
                self.log(f"✅ Servidor OK - Status: {response.status_code} - Tempo: {tempo_resposta:.2f}s")
                self.tentativas_falha = 0
                
                # Verificar performance
                if tempo_resposta > self.tempo_max_resposta:
                    self.log(f"⚠️  Resposta lenta: {tempo_resposta:.2f}s > {self.tempo_max_resposta}s", "WARN")
                
                return True
            else:
                self.log(f"❌ Servidor retornou status {response.status_code}", "ERROR")
                return False
                
        except requests.exceptions.Timeout:
            self.log(f"⏰ Timeout na resposta do servidor (> {self.timeout_request}s)", "ERROR")
            return False
        except requests.exceptions.ConnectionError:
            self.log("🔌 Erro de conexão - servidor não está respondendo", "ERROR")
            return False
        except Exception as e:
            self.log(f"❌ Erro inesperado: {str(e)}", "ERROR")
            return False
    
    def iniciar_servidor(self):
        """Inicia o servidor Flask"""
        try:
            self.log("🚀 Iniciando servidor Flask...", "INFO")
            
            # Mudar para o diretório do backend
            os.chdir(os.path.dirname(os.path.abspath(__file__)))
            
            # Comando para iniciar o servidor
            cmd = [sys.executable, "app.py"]
            
            # Iniciar processo
            self.servidor_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            self.log(f"📊 Processo servidor iniciado com PID: {self.servidor_process.pid}", "INFO")
            
            # Aguardar um pouco para o servidor inicializar
            time.sleep(5)
            
            return True
            
        except Exception as e:
            self.log(f"❌ Erro ao iniciar servidor: {str(e)}", "ERROR")
            return False
    
    def parar_servidor(self):
        """Para o servidor Flask"""
        if self.servidor_process:
            try:
                self.log("🛑 Parando servidor...", "INFO")
                self.servidor_process.terminate()
                
                # Aguardar até 10 segundos para terminar graciosamente
                try:
                    self.servidor_process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    self.log("⚠️  Servidor não parou graciosamente, forçando...", "WARN")
                    self.servidor_process.kill()
                
                self.log("✅ Servidor parado com sucesso", "INFO")
                
            except Exception as e:
                self.log(f"❌ Erro ao parar servidor: {str(e)}", "ERROR")
    
    def reiniciar_servidor(self):
        """Reinicia o servidor Flask"""
        self.log("🔄 Reiniciando servidor...", "INFO")
        self.parar_servidor()
        time.sleep(2)  # Aguardar um pouco
        return self.iniciar_servidor()
    
    def verificar_memoria(self):
        """Verifica uso de memória do processo"""
        if not self.servidor_process:
            return 0
        
        try:
            import psutil
            processo = psutil.Process(self.servidor_process.pid)
            memoria_percent = processo.memory_percent()
            
            if memoria_percent > self.memoria_max:
                self.log(f"⚠️  Uso de memória alto: {memoria_percent:.1f}% > {self.memoria_max}%", "WARN")
            
            return memoria_percent
            
        except ImportError:
            self.log("📦 psutil não instalado - pulando verificação de memória", "INFO")
            return 0
        except Exception as e:
            self.log(f"❌ Erro ao verificar memória: {str(e)}", "ERROR")
            return 0
    
    def gerar_relatorio_status(self):
        """Gera relatório de status do servidor"""
        try:
            status = {
                "timestamp": datetime.now().isoformat(),
                "servidor_rodando": self.servidor_process and self.servidor_process.poll() is None,
                "tentativas_falha": self.tentativas_falha,
                "ultimo_check": self.ultimo_check.isoformat() if self.ultimo_check else None,
                "pid": self.servidor_process.pid if self.servidor_process else None
            }
            
            # Salvar relatório
            with open("status_servidor.json", "w", encoding="utf-8") as f:
                json.dump(status, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            self.log(f"❌ Erro ao gerar relatório: {str(e)}", "ERROR")
    
    def monitorar(self):
        """Loop principal de monitoramento"""
        self.log("🎯 Iniciando monitoramento contínuo...", "INFO")
        
        # Iniciar servidor se não estiver rodando
        if not self.iniciar_servidor():
            self.log("❌ Falha ao iniciar servidor inicial", "ERROR")
            return
        
        while self.running:
            try:
                self.ultimo_check = datetime.now()
                
                # Verificar se o servidor está respondendo
                if not self.verificar_servidor():
                    self.tentativas_falha += 1
                    self.log(f"❌ Falha #{self.tentativas_falha}/{self.max_tentativas}", "ERROR")
                    
                    # Se atingiu o limite de tentativas, reiniciar
                    if self.tentativas_falha >= self.max_tentativas:
                        self.log("🔄 Limite de tentativas atingido - reiniciando servidor", "WARN")
                        if not self.reiniciar_servidor():
                            self.log("❌ Falha ao reiniciar servidor", "ERROR")
                        self.tentativas_falha = 0
                else:
                    # Verificar memória periodicamente
                    if self.tentativas_falha == 0:  # Só verificar se servidor está OK
                        memoria = self.verificar_memoria()
                        if memoria > 0:
                            self.log(f"💾 Memória: {memoria:.1f}%", "INFO")
                
                # Gerar relatório de status
                self.gerar_relatorio_status()
                
                # Aguardar próximo check
                time.sleep(self.intervalo_check)
                
            except KeyboardInterrupt:
                self.log("🛑 Interrupção manual detectada", "INFO")
                break
            except Exception as e:
                self.log(f"❌ Erro no loop de monitoramento: {str(e)}", "ERROR")
                time.sleep(self.intervalo_check)
        
        self.log("👋 Monitoramento finalizado", "INFO")
        self.parar_servidor()

def main():
    """Função principal"""
    print("🎓 EDU PLATAFORMA - MONITOR DE SERVIDOR")
    print("="*50)
    
    # Verificar se o arquivo app.py existe
    if not os.path.exists("app.py"):
        print("❌ ERRO: Arquivo app.py não encontrado!")
        print("💡 Execute este script no diretório backend/")
        return
    
    # Criar instância do monitor
    monitor = MonitorServidor()
    
    try:
        # Iniciar monitoramento
        monitor.monitorar()
    except Exception as e:
        print(f"❌ Erro crítico: {str(e)}")
        monitor.parar_servidor()

if __name__ == "__main__":
    main() 