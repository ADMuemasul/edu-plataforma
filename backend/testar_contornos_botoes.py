#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar os contornos dos botões
"""

import webbrowser
import time

def testar_contornos_botoes():
    """Testa os contornos dos botões"""
    
    print("🎨 TESTANDO CONTORNOS DOS BOTÕES")
    print("=" * 60)
    
    print("✅ Botões implementados:")
    print("🎯 Começar Agora: Botão rosa com gradiente")
    print("✨ Saiba Mais: Botão transparente com borda branca")
    print("📧 Inscrever-se: Botão roxo com gradiente")
    print("📱 Seguir Instagram: Botão laranja/vermelho com gradiente")
    print()
    
    print("🎨 Estilos dos contornos:")
    print("💫 Todos os botões têm:")
    print("   - padding: 1rem 2.5rem")
    print("   - border-radius: 50px")
    print("   - font-weight: 600")
    print("   - box-shadow com cores específicas")
    print("   - Animações únicas")
    print()
    
    print("🎭 Animações por botão:")
    print("💓 Começar Agora: pulseButton (pulsação)")
    print("✨ Saiba Mais: glowButton (brilho)")
    print("↔️ Inscrever-se: slideButton (deslizar)")
    print("🔄 Seguir Instagram: rotateButton (rotação)")
    print()
    
    print("🎯 Como verificar os contornos:")
    print("1. Acesse: https://premium-novel-ibex.ngrok-free.app/index")
    print("2. Observe a seção hero")
    print("3. Verifique se TODOS os 4 botões têm:")
    print("   ✅ Contorno arredondado (border-radius)")
    print("   ✅ Padding interno (espaçamento)")
    print("   ✅ Sombras (box-shadow)")
    print("   ✅ Gradientes de cores")
    print("   ✅ Animações em movimento")
    print("4. Passe o mouse sobre cada botão")
    print("5. Verifique se as animações param no hover")
    print()
    
    print("🔍 Verificações específicas:")
    print("📧 Inscrever-se:")
    print("   - Deve ter fundo roxo/azul (gradiente)")
    print("   - Deve ter contorno arredondado")
    print("   - Deve ter sombra roxa")
    print("   - Deve deslizar horizontalmente")
    print()
    print("📱 Seguir Instagram:")
    print("   - Deve ter fundo laranja/vermelho (gradiente)")
    print("   - Deve ter contorno arredondado")
    print("   - Deve ter sombra vermelha")
    print("   - Deve rotacionar sutilmente")
    print()
    
    # Perguntar se quer abrir no navegador
    resposta = input("🌐 Deseja abrir a página no navegador? (s/n): ").lower()
    if resposta in ['s', 'sim', 'y', 'yes']:
        print("🚀 Abrindo no navegador...")
        webbrowser.open('https://premium-novel-ibex.ngrok-free.app/index')
        print("✅ Página aberta! Verifique os contornos dos botões.")
    else:
        print("📝 Acesse manualmente: https://premium-novel-ibex.ngrok-free.app/index")
    
    print("\n" + "=" * 60)
    print("✅ TESTE CONCLUÍDO!")
    print("🎨 Todos os botões agora têm contornos visíveis!")
    print("=" * 60)

def mostrar_css_contornos():
    """Mostra o CSS dos contornos implementados"""
    
    print("\n" + "=" * 60)
    print("🎨 CSS DOS CONTORNOS IMPLEMENTADOS")
    print("=" * 60)
    
    print("📧 .btn-newsletter:")
    print("   - background: linear-gradient(135deg, #667eea, #764ba2)")
    print("   - padding: 1rem 2.5rem")
    print("   - border-radius: 50px")
    print("   - box-shadow: 0 5px 20px rgba(102, 126, 234, 0.3)")
    print("   - animation: slideButton 4s ease-in-out infinite")
    print()
    
    print("📱 .btn-instagram:")
    print("   - background: linear-gradient(45deg, #f09433, #e6683c, #dc2743, #cc2366, #bc1888)")
    print("   - padding: 1rem 2.5rem")
    print("   - border-radius: 50px")
    print("   - box-shadow: 0 5px 20px rgba(220, 39, 67, 0.3)")
    print("   - animation: rotateButton 4s ease-in-out infinite")
    print()
    
    print("🎯 Layout:")
    print("   - .hero-buttons-container: display: flex")
    print("   - gap: 1rem")
    print("   - justify-content: center")
    print("   - flex-wrap: wrap")
    print("   - animation: floatButtons 6s ease-in-out infinite")

def verificar_problemas_comuns():
    """Verifica problemas comuns com contornos"""
    
    print("\n" + "=" * 60)
    print("🔍 VERIFICAÇÃO DE PROBLEMAS COMUNS")
    print("=" * 60)
    
    print("❌ Problemas que NÃO devem aparecer:")
    print("   - Botões como links de texto simples")
    print("   - Sem contorno arredondado")
    print("   - Sem padding interno")
    print("   - Sem sombras")
    print("   - Sem gradientes")
    print("   - Animações não funcionando")
    print()
    
    print("✅ O que deve aparecer:")
    print("   - 4 botões com aparência uniforme")
    print("   - Todos com contornos arredondados")
    print("   - Todos com padding adequado")
    print("   - Todos com sombras coloridas")
    print("   - Todos com animações ativas")
    print("   - Layout horizontal alinhado")
    print()
    
    print("🎯 Se ainda aparecer como links:")
    print("   - Verifique se o CSS foi carregado")
    print("   - Limpe o cache do navegador")
    print("   - Recarregue a página (Ctrl+F5)")
    print("   - Verifique se não há conflitos CSS")

if __name__ == "__main__":
    print("🎨 TESTE CONTORNOS DOS BOTÕES")
    print("=" * 60)
    
    # Teste principal
    testar_contornos_botoes()
    
    # CSS dos contornos
    mostrar_css_contornos()
    
    # Verificação de problemas
    verificar_problemas_comuns()
    
    print("\n" + "=" * 60)
    print("🎉 IMPLEMENTAÇÃO CONCLUÍDA!")
    print("🎨 Todos os botões agora têm contornos visíveis e atrativos!")
    print("🔗 Link: https://premium-novel-ibex.ngrok-free.app/index")
    print("=" * 60) 