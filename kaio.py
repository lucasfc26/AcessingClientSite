from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

Type_comp = True
User_comp = "erlandia@primare.com.br"
Pass_comp = "Pri2604@"
# ScPs_comp
Type_User_Name = "username"
Type_Pass_ID = "privatepwd"

driver = webdriver.Chrome()
driver.get("https://www.enel.com.br/pt-ceara/login.html")

wait = WebDriverWait(driver, 15)


# Aceita cookies
try:
    botao_cookies = wait.until(
        EC.element_to_be_clickable((By.ID, "truste-consent-button"))
    )
    botao_cookies.click()
    print("✔ Cookies aceitos.")
except:
    print("⚠ Botão de cookies não apareceu ou já foi aceito.")

# Seleciona a região ENEL CEARÁ
try:
    botao_regiao = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.selectbrazilregion[data-loc-path="https://www.enel.com.br/pt-ceara"]'))
    )
    botao_regiao.click()
    print("✔ Região ENEL CEARÁ selecionada.")
except:
    print("⚠ Botão da região ENEL CEARÁ não foi encontrado.")
    
# Seleção se é pessoa ou empresa
if Type_comp == True:

    Type_User_Name = "emailUsuario"
    Type_Pass_ID = "pwdCompany"

    try:
        empresas_element = wait.until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '#empresas') and contains(text(), 'Empresas')]"))
        )
        driver.execute_script("arguments[0].click();", empresas_element)
        print("✔ Aba 'Empresas' clicada.")
    except Exception as e:
        print(f"⚠ Erro ao clicar em 'Empresas': {e}")

# Aguarda os campos de login diretamente na página
try:
    wait.until(EC.presence_of_element_located((By.NAME, Type_User_Name)))
    driver.find_element(By.NAME, Type_User_Name).send_keys(User_comp)

    wait.until(EC.presence_of_element_located((By.ID, Type_Pass_ID)))
    driver.find_element(By.ID, Type_Pass_ID).send_keys(Pass_comp + Keys.RETURN)

    print("✔ Login e senha preenchidos.")
except Exception as e:
    print(f"⚠ Erro ao preencher login ou senha: {e}")

input("Pressione Enter para fechar...")
driver.quit()