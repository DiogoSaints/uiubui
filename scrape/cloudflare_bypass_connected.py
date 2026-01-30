"""
Script para testar bypass do Cloudflare no Reclame Aqui
Conectando a uma instância do Chrome já aberta (com seu perfil)
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import time

# Credenciais
LOGIN_URL = "https://www.reclameaqui.com.br/area-da-empresa/"
EMAIL = "sac10@bbbaterias.com.br"
SENHA = "Simonesac1903"

def main():
    print("🚀 Iniciando teste de bypass Cloudflare...")
    print("")
    print("⚠️  IMPORTANTE: Este script se conecta ao Chrome que você já abriu!")
    print("📋 PASSO A PASSO:")
    print("1. Abra um terminal NOVO (Prompt de Comando)")
    print("2. Cole este comando:")
    print('   "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" --remote-debugging-port=9222')
    print("3. Aguarde o Chrome abrir")
    print("4. Volte aqui e pressione ENTER para continuar")
    print("")
    input("Pressione ENTER quando o Chrome estiver aberto com o comando acima...")
    
    # Configurar opções para conectar ao Chrome existente
    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    
    try:
        # Conectar ao Chrome já aberto
        print("🔌 Conectando ao Chrome aberto...")
        driver = webdriver.Chrome(options=options)
        print("✅ Conectado ao Chrome com sucesso!")
        
        # Navegar para a página de login
        print(f"📍 Navegando para: {LOGIN_URL}")
        driver.get(LOGIN_URL)
        
        # Aguardar um pouco para ver se aparece challenge do Cloudflare
        print("⏳ Aguardando carregamento da página (verificando Cloudflare)...")
        time.sleep(5)
        
        # Verificar se há challenge do Cloudflare
        page_source = driver.page_source.lower()
        if "cloudflare" in page_source or "checking your browser" in page_source:
            print("🛡️  Cloudflare detectado! Aguardando bypass...")
            time.sleep(10)  # Aguardar mais tempo para o bypass
        else:
            print("✅ Nenhum challenge do Cloudflare detectado!")
        
        # Tentar encontrar o formulário de login
        print("🔍 Procurando formulário de login...")
        wait = WebDriverWait(driver, 20)
        
        # Possíveis seletores para o campo de email
        email_selectors = [
            (By.ID, "email"),
            (By.NAME, "email"),
            (By.CSS_SELECTOR, "input[type='email']"),
            (By.CSS_SELECTOR, "input[placeholder*='email' i]"),
            (By.CSS_SELECTOR, "input[placeholder*='e-mail' i]"),
            (By.XPATH, "//input[contains(@type, 'email')]"),
        ]
        
        email_field = None
        for by, selector in email_selectors:
            try:
                email_field = wait.until(EC.presence_of_element_located((by, selector)))
                print(f"✅ Campo de email encontrado usando: {selector}")
                break
            except:
                continue
        
        if not email_field:
            print("❌ Não foi possível encontrar o campo de email!")
            print("📸 Tirando screenshot para análise...")
            driver.save_screenshot("erro_campo_email.png")
            print("💾 Screenshot salvo como: erro_campo_email.png")
            print("\n⚠️  O navegador vai continuar aberto para você analisar.")
            print("Pressione ENTER quando quiser encerrar...")
            input()
            return
        
        # Preencher email
        print(f"✍️  Preenchendo email: {EMAIL}")
        email_field.clear()
        email_field.send_keys(EMAIL)
        time.sleep(1)
        
        # Procurar campo de senha
        password_selectors = [
            (By.ID, "password"),
            (By.ID, "senha"),
            (By.NAME, "password"),
            (By.NAME, "senha"),
            (By.CSS_SELECTOR, "input[type='password']"),
            (By.XPATH, "//input[contains(@type, 'password')]"),
        ]
        
        password_field = None
        for by, selector in password_selectors:
            try:
                password_field = driver.find_element(by, selector)
                print(f"✅ Campo de senha encontrado usando: {selector}")
                break
            except:
                continue
        
        if not password_field:
            print("❌ Não foi possível encontrar o campo de senha!")
            print("📸 Tirando screenshot para análise...")
            driver.save_screenshot("erro_campo_senha.png")
            print("💾 Screenshot salvo como: erro_campo_senha.png")
            print("\n⚠️  O navegador vai continuar aberto para você analisar.")
            print("Pressione ENTER quando quiser encerrar...")
            input()
            return
        
        # Preencher senha
        print("✍️  Preenchendo senha...")
        password_field.clear()
        password_field.send_keys(SENHA)
        time.sleep(1)
        
        # Procurar botão de login
        login_button_selectors = [
            (By.CSS_SELECTOR, "button[type='submit']"),
            (By.XPATH, "//button[contains(text(), 'Entrar')]"),
            (By.XPATH, "//button[contains(text(), 'Login')]"),
            (By.XPATH, "//input[@type='submit']"),
            (By.CSS_SELECTOR, "input[type='submit']"),
        ]
        
        login_button = None
        for by, selector in login_button_selectors:
            try:
                login_button = driver.find_element(by, selector)
                print(f"✅ Botão de login encontrado usando: {selector}")
                break
            except:
                continue
        
        if not login_button:
            print("❌ Não foi possível encontrar o botão de login!")
            print("📸 Tirando screenshot para análise...")
            driver.save_screenshot("erro_botao_login.png")
            print("💾 Screenshot salvo como: erro_botao_login.png")
            print("\n⚠️  O navegador vai continuar aberto para você analisar.")
            print("Pressione ENTER quando quiser encerrar...")
            input()
            return
        
        # Clicar no botão de login
        print("🖱️  Clicando no botão de login...")
        login_button.click()
        
        # Aguardar processamento
        print("⏳ Aguardando processamento do login...")
        time.sleep(5)
        
        # Verificar resultado
        current_url = driver.current_url
        print(f"📍 URL atual: {current_url}")
        
        # Tirar screenshot final
        print("📸 Tirando screenshot final...")
        driver.save_screenshot("resultado_login.png")
        print("💾 Screenshot salvo como: resultado_login.png")
        
        # Verificar se login foi bem-sucedido
        if "area-da-empresa" in current_url and "login" not in current_url.lower():
            print("🎉 LOGIN BEM-SUCEDIDO!")
            print("✅ Bypass do Cloudflare funcionou!")
        else:
            print("⚠️  Login pode não ter sido bem-sucedido. Verifique o screenshot.")
        
        # Aguardar antes de fechar
        print("\n⚠️  O navegador vai continuar aberto para você visualizar.")
        print("Pressione ENTER quando quiser encerrar o script...")
        input()
        
    except Exception as e:
        print(f"❌ Erro durante execução: {str(e)}")
        print("📸 Tirando screenshot do erro...")
        try:
            driver.save_screenshot("erro_geral.png")
            print("💾 Screenshot salvo como: erro_geral.png")
        except:
            pass
        print("\n⚠️  O navegador vai continuar aberto para análise.")
        print("Pressione ENTER quando quiser encerrar...")
        input()
    
    print("✅ Script encerrado!")
    print("⚠️  IMPORTANTE: O Chrome vai continuar aberto. Feche manualmente se quiser.")

if __name__ == "__main__":
    main()
