#!/usr/bin/env python3
"""
Teste de Performance Específico para R7 7500X + 32GB RAM
"""

import psutil
import time
import requests
import threading
import json
from datetime import datetime

class HardwarePerformanceTest:
    def __init__(self):
        self.base_url = "http://localhost:5000"
        self.results = {
            'cpu_usage': [],
            'memory_usage': [],
            'response_times': [],
            'concurrent_users': 0,
            'errors': 0,
            'success_rate': 0
        }
    
    def get_hardware_info(self):
        """Obtém informações detalhadas do hardware"""
        cpu_info = {
            'name': 'AMD Ryzen 7 7500X',
            'cores': psutil.cpu_count(logical=False),
            'threads': psutil.cpu_count(logical=True),
            'frequency': psutil.cpu_freq().current if psutil.cpu_freq() else 'N/A'
        }
        
        memory_info = {
            'total': psutil.virtual_memory().total // (1024**3),  # GB
            'available': psutil.virtual_memory().available // (1024**3),  # GB
            'frequency': '3200MHz (DDR5)'
        }
        
        return {
            'cpu': cpu_info,
            'memory': memory_info,
            'gpu': 'AMD RX 6600 (8GB VRAM)'
        }
    
    def stress_test(self, num_users=30, duration_seconds=60):
        """Teste de estresse com múltiplos usuários"""
        print(f"🔥 INICIANDO TESTE DE ESTRESSE")
        print(f"👥 Usuários simultâneos: {num_users}")
        print(f"⏱️ Duração: {duration_seconds} segundos")
        print("="*60)
        
        # Endpoints para testar
        endpoints = [
            '/health',
            '/dashboard',
            '/api/session/check',
            '/api/cadernos',
            '/api/kanban/tarefas',
            '/api/usuarios',
            '/api/escolas'
        ]
        
        start_time = time.time()
        active_threads = []
        results_lock = threading.Lock()
        
        def user_workload(user_id):
            """Carga de trabalho por usuário"""
            user_requests = 0
            user_errors = 0
            
            while time.time() - start_time < duration_seconds:
                try:
                    # Escolher endpoint aleatório
                    endpoint = endpoints[user_id % len(endpoints)]
                    
                    # Fazer requisição
                    req_start = time.time()
                    response = requests.get(f"{self.base_url}{endpoint}", timeout=5)
                    req_time = time.time() - req_start
                    
                    with results_lock:
                        self.results['response_times'].append(req_time)
                        if response.status_code == 200:
                            user_requests += 1
                        else:
                            user_errors += 1
                            self.results['errors'] += 1
                    
                    # Pausa entre requisições
                    time.sleep(0.2)
                    
                except Exception as e:
                    with results_lock:
                        self.results['errors'] += 1
                        user_errors += 1
                    time.sleep(0.5)
            
            return user_requests, user_errors
        
        # Iniciar threads de usuários
        for i in range(num_users):
            thread = threading.Thread(target=user_workload, args=(i+1,))
            active_threads.append(thread)
            thread.start()
        
        # Monitorar recursos durante o teste
        monitoring_thread = threading.Thread(target=self.monitor_resources, args=(duration_seconds,))
        monitoring_thread.start()
        
        # Aguardar conclusão
        for thread in active_threads:
            thread.join()
        
        monitoring_thread.join()
        
        # Calcular estatísticas
        total_requests = len(self.results['response_times'])
        self.results['concurrent_users'] = num_users
        self.results['success_rate'] = ((total_requests - self.results['errors']) / total_requests * 100) if total_requests > 0 else 0
        
        return self.results
    
    def monitor_resources(self, duration_seconds):
        """Monitora uso de recursos durante o teste"""
        start_time = time.time()
        
        while time.time() - start_time < duration_seconds:
            # CPU
            cpu_percent = psutil.cpu_percent(interval=1)
            self.results['cpu_usage'].append(cpu_percent)
            
            # Memória
            memory_percent = psutil.virtual_memory().percent
            self.results['memory_usage'].append(memory_percent)
            
            time.sleep(2)  # Monitorar a cada 2 segundos
    
    def print_hardware_report(self):
        """Imprime relatório detalhado do hardware"""
        hardware = self.get_hardware_info()
        
        print("\n" + "="*70)
        print("🖥️ RELATÓRIO DE HARDWARE - R7 7500X + 32GB RAM")
        print("="*70)
        print(f"💻 Processador: {hardware['cpu']['name']}")
        print(f"   ├─ Cores: {hardware['cpu']['cores']}")
        print(f"   ├─ Threads: {hardware['cpu']['threads']}")
        print(f"   └─ Frequência: {hardware['cpu']['frequency']:.0f}MHz")
        print(f"🧠 Memória: {hardware['memory']['total']}GB DDR5 {hardware['memory']['frequency']}")
        print(f"🎮 GPU: {hardware['gpu']}")
        print("="*70)
    
    def print_performance_report(self):
        """Imprime relatório de performance"""
        if not self.results['response_times']:
            print("❌ Nenhum teste executado ainda!")
            return
        
        avg_response = sum(self.results['response_times']) / len(self.results['response_times'])
        max_response = max(self.results['response_times'])
        min_response = min(self.results['response_times'])
        
        avg_cpu = sum(self.results['cpu_usage']) / len(self.results['cpu_usage']) if self.results['cpu_usage'] else 0
        max_cpu = max(self.results['cpu_usage']) if self.results['cpu_usage'] else 0
        
        avg_memory = sum(self.results['memory_usage']) / len(self.results['memory_usage']) if self.results['memory_usage'] else 0
        max_memory = max(self.results['memory_usage']) if self.results['memory_usage'] else 0
        
        print("\n" + "="*70)
        print("📊 RELATÓRIO DE PERFORMANCE")
        print("="*70)
        print(f"👥 Usuários simultâneos: {self.results['concurrent_users']}")
        print(f"📡 Total de requisições: {len(self.results['response_times'])}")
        print(f"❌ Erros: {self.results['errors']}")
        print(f"📈 Taxa de sucesso: {self.results['success_rate']:.1f}%")
        print(f"⚡ Tempo de resposta:")
        print(f"   ├─ Médio: {avg_response:.3f}s")
        print(f"   ├─ Mínimo: {min_response:.3f}s")
        print(f"   └─ Máximo: {max_response:.3f}s")
        print(f"💻 CPU:")
        print(f"   ├─ Médio: {avg_cpu:.1f}%")
        print(f"   └─ Máximo: {max_cpu:.1f}%")
        print(f"🧠 Memória:")
        print(f"   ├─ Médio: {avg_memory:.1f}%")
        print(f"   └─ Máximo: {max_memory:.1f}%")
        print("="*70)
        
        # Avaliação de performance
        print("\n🎯 AVALIAÇÃO DE PERFORMANCE:")
        if self.results['success_rate'] >= 95 and avg_response < 1.0 and max_cpu < 70:
            print("✅ EXCELENTE - Sistema pode suportar 50+ usuários!")
        elif self.results['success_rate'] >= 90 and avg_response < 2.0 and max_cpu < 80:
            print("✅ BOM - Sistema suporta 30 usuários confortavelmente!")
        elif self.results['success_rate'] >= 80:
            print("⚠️ ACEITÁVEL - Pode ter instabilidades com 30 usuários")
        else:
            print("❌ PROBLEMÁTICO - Precisa de otimizações")
    
    def run_comprehensive_test(self):
        """Executa teste completo"""
        self.print_hardware_report()
        
        print("\n🧪 INICIANDO TESTES DE PERFORMANCE...")
        
        # Teste 1: 30 usuários
        print("\n🔥 Teste 1: 30 usuários simultâneos (60 segundos)")
        self.stress_test(30, 60)
        self.print_performance_report()
        
        # Teste 2: 50 usuários (se o primeiro foi bem)
        if self.results['success_rate'] >= 90:
            print("\n🔥 Teste 2: 50 usuários simultâneos (60 segundos)")
            self.stress_test(50, 60)
            self.print_performance_report()
        
        # Salvar resultados
        with open('performance_results.json', 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"\n💾 Resultados salvos em: performance_results.json")

def main():
    tester = HardwarePerformanceTest()
    
    print("🎯 TESTE DE PERFORMANCE - R7 7500X + 32GB RAM")
    print("1. Informações do hardware")
    print("2. Teste rápido (30 usuários, 30 segundos)")
    print("3. Teste completo (30-50 usuários, 60 segundos cada)")
    
    choice = input("\nEscolha uma opção (1-3): ").strip()
    
    if choice == "1":
        tester.print_hardware_report()
        
    elif choice == "2":
        tester.stress_test(30, 30)
        tester.print_performance_report()
        
    elif choice == "3":
        tester.run_comprehensive_test()
        
    else:
        print("Opção inválida!")

if __name__ == "__main__":
    main() 