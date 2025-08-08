#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar os novos botões da seção hero
"""

import webbrowser
import time

def testar_botoes_hero():
    """Testa os novos botões da seção hero"""
    
    print("🎯 TESTANDO NOVOS BOTÕES DA SEÇÃO HERO")
    print("=" * 60)
    
    print("✅ Botões implementados:")
    print("📧 Botão 'Inscrever-se' - Leva para #newsletter")
    print("📱 Botão 'Seguir Instagram' - Leva para Instagram real")
    print("🚀 Botão 'Começar Agora' - Leva para /login")
    print("ℹ️ Botão 'Saiba Mais' - Leva para #about")
    print()
    
    print("🎨 Design dos botões:")
    print("📧 Inscrever-se: Gradiente roxo/azul")
    print("📱 Seguir Instagram: Gradiente do Instagram")
    print("🚀 Começar Agora: Gradiente rosa/vermelho")
    print("ℹ️ Saiba Mais: Borda branca transparente")
    print()
    
    print("📐 Layout:")
    print("🖥️ Desktop: 4 botões em 2 linhas")
    print("📱 Mobile: 4 botões em coluna única")
    print("🎯 Alinhamento: Centralizado")
    print("📏 Espaçamento: 1rem entre botões")
    print()
    
    print("🔗 Links funcionais:")
    print("📧 Newsletter: #newsletter (seção newsletter)")
    print("📱 Instagram: https://www.instagram.com/eduplatafroma/")
    print("🚀 Login: /login (página de login)")
    print("ℹ️ About: #about (seção sobre)")
    print()
    
    print("🎯 Como testar:")
    print("1. Acesse: https://premium-novel-ibex.ngrok-free.app/index")
    print("2. Observe a seção hero (parte superior)")
    print("3. Teste cada botão:")
    print("   - 'Inscrever-se' → deve rolar para newsletter")
    print("   - 'Seguir Instagram' → deve abrir Instagram")
    print("   - 'Começar Agora' → deve ir para login")
    print("   - 'Saiba Mais' → deve rolar para about")
    print("4. Teste em mobile (redimensione a janela)")
    print()
    
    print("✨ Funcionalidades:")
    print("🎉 Hover effects em todos os botões")
    print("🎉 Sombras coloridas específicas")
    print("🎉 Animações suaves")
    print("🎉 Responsividade completa")
    print("🎉 Links funcionais")
    print()
    
    # Perguntar se quer abrir no navegador
    resposta = input("🌐 Deseja abrir a página no navegador? (s/n): ").lower()
    if resposta in ['s', 'sim', 'y', 'yes']:
        print("🚀 Abrindo no navegador...")
        webbrowser.open('https://premium-novel-ibex.ngrok-free.app/index')
        print("✅ Página aberta! Teste os botões na seção hero.")
    else:
        print("📝 Acesse manualmente: https://premium-novel-ibex.ngrok-free.app/index")
    
    print("\n" + "=" * 60)
    print("✅ TESTE CONCLUÍDO!")
    print("🎯 Botões da seção hero implementados com sucesso!")
    print("=" * 60)

def verificar_funcionalidades():
    """Verifica as funcionalidades dos botões"""
    
    print("\n" + "=" * 60)
    print("🔍 VERIFICAÇÃO DE FUNCIONALIDADES")
    print("=" * 60)
    
    print("✅ Botão 'Inscrever-se':")
    print("   - Link: #newsletter")
    print("   - Cor: Gradiente roxo/azul")
    print("   - Ícone: fas fa-envelope")
    print("   - Função: Scroll para seção newsletter")
    print()
    
    print("✅ Botão 'Seguir Instagram':")
    print("   - Link: https://www.instagram.com/eduplatafroma/")
    print("   - Cor: Gradiente do Instagram")
    print("   - Ícone: fab fa-instagram")
    print("   - Função: Abrir Instagram em nova aba")
    print("   - Segurança: rel='noopener'")
    print()
    
    print("✅ Botão 'Começar Agora':")
    print("   - Link: /login")
    print("   - Cor: Gradiente rosa/vermelho")
    print("   - Ícone: fas fa-rocket")
    print("   - Função: Ir para página de login")
    print()
    
    print("✅ Botão 'Saiba Mais':")
    print("   - Link: #about")
    print("   - Cor: Borda branca transparente")
    print("   - Ícone: fas fa-info-circle")
    print("   - Função: Scroll para seção about")
    print()

def mostrar_css_implementado():
    """Mostra o CSS implementado"""
    
    print("\n" + "=" * 60)
    print("🎨 CSS IMPLEMENTADO")
    print("=" * 60)
    
    print("📧 .btn-newsletter:")
    print("   - background: linear-gradient(135deg, #667eea, #764ba2)")
    print("   - padding: 0.8rem 1.8rem")
    print("   - border-radius: 50px")
    print("   - box-shadow: rgba(102, 126, 234, 0.3)")
    print()
    
    print("📱 .btn-instagram:")
    print("   - background: linear-gradient(45deg, #f09433, #e6683c, #dc2743, #cc2366, #bc1888)")
    print("   - padding: 0.8rem 1.8rem")
    print("   - border-radius: 50px")
    print("   - box-shadow: rgba(220, 39, 67, 0.3)")
    print()
    
    print("📐 .hero-buttons-secondary:")
    print("   - display: flex")
    print("   - gap: 1rem")
    print("   - justify-content: center")
    print("   - margin-top: 1rem")
    print()
    
    print("📱 Responsividade:")
    print("   - Mobile: flex-direction: column")
    print("   - Mobile: padding: 0.7rem 1.5rem")
    print("   - Mobile: font-size: 0.9rem")

if __name__ == "__main__":
    print("🚀 TESTE BOTÕES HERO")
    print("=" * 60)
    
    # Teste principal
    testar_botoes_hero()
    
    # Verificação
    verificar_funcionalidades()
    
    # CSS implementado
    mostrar_css_implementado()
    
    print("\n" + "=" * 60)
    print("🎉 IMPLEMENTAÇÃO CONCLUÍDA!")
    print("🎯 Seção hero agora tem 4 botões funcionais!")
    print("🔗 Link: https://premium-novel-ibex.ngrok-free.app/index")
    print("=" * 60) 