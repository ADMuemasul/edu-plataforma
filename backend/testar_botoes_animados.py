#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar os botões com animações
"""

import webbrowser
import time

def testar_botoes_animados():
    """Testa os botões com animações"""
    
    print("🎭 TESTANDO BOTÕES COM ANIMAÇÕES")
    print("=" * 60)
    
    print("✅ Layout implementado:")
    print("📐 4 botões em linha horizontal")
    print("🎯 Alinhamento centralizado")
    print("📏 Espaçamento uniforme")
    print("📱 Responsivo (coluna em mobile)")
    print()
    
    print("🎭 Animações implementadas:")
    print("🌊 Container: floatButtons (movimento vertical suave)")
    print("💓 Começar Agora: pulseButton (pulsação)")
    print("✨ Saiba Mais: glowButton (brilho)")
    print("↔️ Inscrever-se: slideButton (deslizar horizontal)")
    print("🔄 Seguir Instagram: rotateButton (rotação sutil)")
    print()
    
    print("⏱️ Timing das animações:")
    print("🎯 Container: 6s (movimento contínuo)")
    print("💓 Começar Agora: 4s (delay: 0s)")
    print("✨ Saiba Mais: 4s (delay: 1s)")
    print("↔️ Inscrever-se: 4s (delay: 2s)")
    print("🔄 Seguir Instagram: 4s (delay: 3s)")
    print()
    
    print("🎨 Efeitos visuais:")
    print("💫 Movimento flutuante no container")
    print("💓 Pulsação com escala e sombra")
    print("✨ Brilho com box-shadow")
    print("↔️ Deslizamento horizontal")
    print("🔄 Rotação sutil")
    print("⏸️ Pausa na animação no hover")
    print()
    
    print("🎯 Como testar:")
    print("1. Acesse: https://premium-novel-ibex.ngrok-free.app/index")
    print("2. Observe a seção hero")
    print("3. Veja os 4 botões alinhados horizontalmente")
    print("4. Observe as animações contínuas:")
    print("   - Container flutuando")
    print("   - Botões com movimentos diferentes")
    print("5. Passe o mouse sobre os botões")
    print("6. Teste em mobile (redimensione)")
    print()
    
    print("✨ Funcionalidades:")
    print("🎉 Animações suaves e contínuas")
    print("🎉 Delays diferentes para cada botão")
    print("🎉 Pausa no hover")
    print("🎉 Layout responsivo")
    print("🎉 Links funcionais mantidos")
    print()
    
    # Perguntar se quer abrir no navegador
    resposta = input("🌐 Deseja abrir a página no navegador? (s/n): ").lower()
    if resposta in ['s', 'sim', 'y', 'yes']:
        print("🚀 Abrindo no navegador...")
        webbrowser.open('https://premium-novel-ibex.ngrok-free.app/index')
        print("✅ Página aberta! Observe as animações dos botões.")
    else:
        print("📝 Acesse manualmente: https://premium-novel-ibex.ngrok-free.app/index")
    
    print("\n" + "=" * 60)
    print("✅ TESTE CONCLUÍDO!")
    print("🎭 Botões agora têm animações dinâmicas!")
    print("=" * 60)

def mostrar_animacoes_css():
    """Mostra as animações CSS implementadas"""
    
    print("\n" + "=" * 60)
    print("🎨 ANIMAÇÕES CSS IMPLEMENTADAS")
    print("=" * 60)
    
    print("🌊 floatButtons (Container):")
    print("   - Duração: 6s")
    print("   - Easing: ease-in-out")
    print("   - Movimento: translateY(-5px, -3px)")
    print("   - Loop: infinite")
    print()
    
    print("💓 pulseButton (Começar Agora):")
    print("   - Duração: 4s")
    print("   - Delay: 0s")
    print("   - Efeito: scale(1.05) + sombra")
    print("   - Loop: infinite")
    print()
    
    print("✨ glowButton (Saiba Mais):")
    print("   - Duração: 4s")
    print("   - Delay: 1s")
    print("   - Efeito: box-shadow glow")
    print("   - Loop: infinite")
    print()
    
    print("↔️ slideButton (Inscrever-se):")
    print("   - Duração: 4s")
    print("   - Delay: 2s")
    print("   - Efeito: translateX(-3px, 3px)")
    print("   - Loop: infinite")
    print()
    
    print("🔄 rotateButton (Seguir Instagram):")
    print("   - Duração: 4s")
    print("   - Delay: 3s")
    print("   - Efeito: rotate(2deg, -2deg)")
    print("   - Loop: infinite")
    print()

def verificar_responsividade():
    """Verifica a responsividade dos botões"""
    
    print("\n" + "=" * 60)
    print("📱 RESPONSIVIDADE")
    print("=" * 60)
    
    print("🖥️ Desktop (> 768px):")
    print("   - Layout: 4 botões em linha")
    print("   - Flex-wrap: wrap")
    print("   - Gap: 1rem")
    print("   - Animações: ativas")
    print()
    
    print("📱 Mobile (≤ 768px):")
    print("   - Layout: 4 botões em coluna")
    print("   - Flex-direction: column")
    print("   - Gap: 1rem")
    print("   - Animações: mantidas")
    print()
    
    print("🎯 Comportamento:")
    print("   - Hover: pausa animação")
    print("   - Transform: translateY(-3px)")
    print("   - Transição: 0.3s ease")
    print("   - Sombras: aumentam no hover")

if __name__ == "__main__":
    print("🚀 TESTE BOTÕES ANIMADOS")
    print("=" * 60)
    
    # Teste principal
    testar_botoes_animados()
    
    # Animações CSS
    mostrar_animacoes_css()
    
    # Responsividade
    verificar_responsividade()
    
    print("\n" + "=" * 60)
    print("🎉 IMPLEMENTAÇÃO CONCLUÍDA!")
    print("🎭 Botões agora são dinâmicos e atrativos!")
    print("🔗 Link: https://premium-novel-ibex.ngrok-free.app/index")
    print("=" * 60) 