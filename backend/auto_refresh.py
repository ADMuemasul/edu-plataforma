#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔄 AUTO REFRESH - EDU PLATAFORMA
Script simples que simula Ctrl+Enter automaticamente no terminal
para manter o servidor Flask ativo e evitar travamentos.

Funcionalidades:
- Detecta quando o servidor para de responder
- Simula Ctrl+Enter automaticamente
- Logs de atividade
- Configurável

Uso: python auto_refresh.py
"""

import time
import requests
import pyautogui
import threading
from datetime import datetime
import sys
import os

class AutoRefresh:
    def __init__(self):
        self.servidor_url = "http://localhost:5000/health"
        self.intervalo_check = 60  # segundos
        self.timeout_request = 15  # segundos
        self.running = True
        self.ultimo_refresh = None
        self.total_refreshes = 0
        self.log_file = "auto_refresh.log"
        
        # Configurações do PyAutoGUI
        pyautogui.FAILSAFE = True  # Mover mouse para canto superior esquerdo para parar
        pyautogui.PAUSE = 0.5  # Pausa entre comandos
        
        print("🔄 AUTO REFRESH - EDU PLATAFORMA")
        print("="*50)
        print(f"📡 URL Monitorada: {self.servidor_url}")
        print(f"⏱️  Intervalo de Check: {self.intervalo_check}s")
        print(f"⏰ Timeout: {self.timeout_request}s")
        print("🖱️  PyAutoGUI configurado para simular Ctrl+Enter")
        print("⚠️  Mova o mouse para o canto superior esquerdo para parar")
        print("="*50)
    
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
    
    def verificar_servidor(self):
        """Verifica se o servidor está respondendo"""
        try:
            response = requests.get(
                self.servidor_url, 
                timeout=self.timeout_request,
                headers={'User-Agent': 'AutoRefresh/1.0'}
            )
            
            if response.status_code == 200:
                self.log("✅ Servidor respondendo normalmente")
                return True
            else:
                self.log(f"❌ Servidor retornou status {response.status_code}")
                return False
                
        except requests.exceptions.Timeout:
            self.log(f"⏰ Timeout na resposta do servidor (> {self.timeout_request}s)")
            return False
        except requests.exceptions.ConnectionError:
            self.log("🔌 Erro de conexão - servidor não está respondendo")
            return False
        except Exception as e:
            self.log(f"❌ Erro inesperado: {str(e)}")
            return False
    
    def simular_ctrl_enter(self):
        """Simula Ctrl+Enter no terminal ativo"""
        try:
            self.log("🔄 Simulando Ctrl+Enter...")
            
            # Pressionar Ctrl+Enter
            pyautogui.hotkey('ctrl', 'enter')
            
            self.ultimo_refresh = datetime.now()
            self.total_refreshes += 1
            
            self.log(f"✅ Ctrl+Enter executado (Total: {self.total_refreshes})")
            return True
            
        except Exception as e:
            self.log(f"❌ Erro ao simular Ctrl+Enter: {str(e)}")
            return False
    
    def aguardar_terminal(self):
        """Aguarda o terminal ficar ativo"""
        try:
            self.log("⏳ Aguardando 3 segundos para o terminal ficar ativo...")
            time.sleep(3)
            
            # Clicar no terminal (assumindo que está na posição padrão)
            # Ajuste as coordenadas conforme necessário
            pyautogui.click(x=100, y=100)  # Posição aproximada do terminal
            time.sleep(1)
            
            self.log("✅ Terminal ativado")
            return True
            
        except Exception as e:
            self.log(f"❌ Erro ao ativar terminal: {str(e)}")
            return False
    
    def monitorar(self):
        """Loop principal de monitoramento"""
        self.log("🎯 Iniciando monitoramento automático...")
        
        while self.running:
            try:
                # Verificar se o servidor está respondendo
                if not self.verificar_servidor():
                    self.log("⚠️  Servidor não está respondendo - executando Ctrl+Enter")
                    
                    # Aguardar terminal ficar ativo
                    if self.aguardar_terminal():
                        # Simular Ctrl+Enter
                        self.simular_ctrl_enter()
                        
                        # Aguardar um pouco para o servidor recuperar
                        time.sleep(10)
                    else:
                        self.log("❌ Não foi possível ativar o terminal")
                else:
                    self.log("✅ Servidor OK - aguardando próximo check...")
                
                # Aguardar próximo check
                time.sleep(self.intervalo_check)
                
            except KeyboardInterrupt:
                self.log("🛑 Interrupção manual detectada")
                break
            except Exception as e:
                self.log(f"❌ Erro no loop de monitoramento: {str(e)}")
                time.sleep(self.intervalo_check)
        
        self.log("👋 Monitoramento finalizado")
        self.gerar_relatorio()
    
    def gerar_relatorio(self):
        """Gera relatório final"""
        try:
            relatorio = {
                "data_finalizacao": datetime.now().isoformat(),
                "total_refreshes": self.total_refreshes,
                "ultimo_refresh": self.ultimo_refresh.isoformat() if self.ultimo_refresh else None,
                "tempo_execucao": "Calculado automaticamente"
            }
            
            # Salvar relatório
            with open("relatorio_auto_refresh.json", "w", encoding="utf-8") as f:
                import json
                json.dump(relatorio, f, indent=2, ensure_ascii=False)
            
            self.log(f"📊 Relatório salvo: {self.total_refreshes} refreshes executados")
            
        except Exception as e:
            self.log(f"❌ Erro ao gerar relatório: {str(e)}")

def main():
    """Função principal"""
    print("🎓 EDU PLATAFORMA - AUTO REFRESH")
    print("="*40)
    
    # Verificar se PyAutoGUI está instalado
    try:
        import pyautogui
    except ImportError:
        print("❌ ERRO: PyAutoGUI não está instalado!")
        print("💡 Instale com: pip install pyautogui")
        return
    
    # Verificar se requests está instalado
    try:
        import requests
    except ImportError:
        print("❌ ERRO: Requests não está instalado!")
        print("💡 Instale com: pip install requests")
        return
    
    # Criar instância do auto refresh
    auto_refresh = AutoRefresh()
    
    try:
        # Iniciar monitoramento
        auto_refresh.monitorar()
    except Exception as e:
        print(f"❌ Erro crítico: {str(e)}")

if __name__ == "__main__":
    main() 