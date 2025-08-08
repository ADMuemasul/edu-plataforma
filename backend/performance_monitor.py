#!/usr/bin/env python3
"""
Monitor de Performance para Múltiplos Usuários
"""

import psutil
import time
import requests
import threading
from datetime import datetime

class PerformanceMonitor:
    def __init__(self):
        self.base_url = "http://localhost:5000"
        self.stats = {
            'requests': 0,
            'errors': 0,
            'avg_response_time': 0,
            'active_connections': 0
        }
    
    def get_system_stats(self):
        """Obtém estatísticas do sistema"""
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return {
            'cpu_percent': cpu_percent,
            'memory_percent': memory.percent,
            'memory_available': memory.available // (1024**3),  # GB
            'disk_percent': disk.percent,
            'disk_free': disk.free // (1024**3)  # GB
        }
    
    def test_endpoint(self, endpoint):
        """Testa um endpoint específico"""
        try:
            start_time = time.time()
            response = requests.get(f"{self.base_url}{endpoint}", timeout=10)
            response_time = time.time() - start_time
            
            self.stats['requests'] += 1
            self.stats['avg_response_time'] = (
                (self.stats['avg_response_time'] * (self.stats['requests'] - 1) + response_time) 
                / self.stats['requests']
            )
            
            return {
                'status': response.status_code,
                'response_time': response_time,
                'success': response.status_code == 200
            }
        except Exception as e:
            self.stats['errors'] += 1
            return {
                'status': 'ERROR',
                'response_time': 0,
                'success': False,
                'error': str(e)
            }
    
    def simulate_multiple_users(self, num_users=30):
        """Simula múltiplos usuários acessando"""
        print(f"🧪 Simulando {num_users} usuários simultâneos...")
        
        endpoints = [
            '/health',
            '/dashboard',
            '/api/session/check',
            '/api/cadernos',
            '/api/kanban/tarefas'
        ]
        
        def user_simulation(user_id):
            """Simula um usuário fazendo requisições"""
            for i in range(5):  # 5 requisições por usuário
                endpoint = endpoints[i % len(endpoints)]
                result = self.test_endpoint(endpoint)
                
                if not result['success']:
                    print(f"❌ Usuário {user_id}: Erro em {endpoint}")
                
                time.sleep(0.5)  # Pausa entre requisições
        
        # Criar threads para simular usuários simultâneos
        threads = []
        for i in range(num_users):
            thread = threading.Thread(target=user_simulation, args=(i+1,))
            threads.append(thread)
            thread.start()
        
        # Aguardar todas as threads terminarem
        for thread in threads:
            thread.join()
    
    def print_report(self):
        """Imprime relatório de performance"""
        system_stats = self.get_system_stats()
        
        print("\n" + "="*60)
        print("📊 RELATÓRIO DE PERFORMANCE")
        print("="*60)
        print(f"🕒 Timestamp: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"💻 CPU: {system_stats['cpu_percent']:.1f}%")
        print(f"🧠 Memória: {system_stats['memory_percent']:.1f}% ({system_stats['memory_available']:.1f}GB livre)")
        print(f"💾 Disco: {system_stats['disk_percent']:.1f}% ({system_stats['disk_free']:.1f}GB livre)")
        print(f"📡 Requisições: {self.stats['requests']}")
        print(f"❌ Erros: {self.stats['errors']}")
        print(f"⚡ Tempo médio de resposta: {self.stats['avg_response_time']:.3f}s")
        print(f"📈 Taxa de sucesso: {((self.stats['requests'] - self.stats['errors']) / self.stats['requests'] * 100):.1f}%")
        print("="*60)
    
    def run_monitoring(self, duration_minutes=5):
        """Executa monitoramento contínuo"""
        print(f"🔍 Iniciando monitoramento por {duration_minutes} minutos...")
        
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        
        while time.time() < end_time:
            # Teste básico de saúde
            health_result = self.test_endpoint('/health')
            
            if not health_result['success']:
                print(f"⚠️ Sistema não está respondendo: {health_result.get('error', 'Unknown error')}")
            else:
                system_stats = self.get_system_stats()
                print(f"✅ Sistema OK | CPU: {system_stats['cpu_percent']:.1f}% | Mem: {system_stats['memory_percent']:.1f}% | Tempo: {health_result['response_time']:.3f}s")
            
            time.sleep(30)  # Verificar a cada 30 segundos
        
        self.print_report()

def main():
    monitor = PerformanceMonitor()
    
    print("🎯 MONITOR DE PERFORMANCE - EDU PLATAFORMA")
    print("1. Teste de saúde básico")
    print("2. Simulação de múltiplos usuários")
    print("3. Monitoramento contínuo")
    
    choice = input("\nEscolha uma opção (1-3): ").strip()
    
    if choice == "1":
        result = monitor.test_endpoint('/health')
        print(f"Resultado: {result}")
        
    elif choice == "2":
        num_users = int(input("Quantos usuários simular? (padrão: 30): ") or "30")
        monitor.simulate_multiple_users(num_users)
        monitor.print_report()
        
    elif choice == "3":
        duration = int(input("Duração em minutos? (padrão: 5): ") or "5")
        monitor.run_monitoring(duration)
        
    else:
        print("Opção inválida!")

if __name__ == "__main__":
    main() 