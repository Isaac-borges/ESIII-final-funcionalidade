"""Page Objects do portal acadêmico: seletores, ações e leituras da interface."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginMatriculaPage:
    def __init__(self, driver, base_url):
        self.driver, self.base_url = driver, base_url
        self.wait = WebDriverWait(driver, 5)

    def abrir(self):
        self.driver.get(f"{self.base_url}/matricula/login")
        self.wait.until(EC.visibility_of_element_located((By.ID, "matricula")))
        return self

    def entrar(self, matricula, senha):
        self.wait.until(EC.visibility_of_element_located((By.ID, "matricula"))).send_keys(matricula)
        self.driver.find_element(By.ID, "senha").send_keys(senha)
        self.wait.until(EC.element_to_be_clickable((By.ID, "btn-entrar"))).click()

    def mensagem_erro(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "mensagem-erro"))).text

    def esta_aberta(self):
        self.wait.until(EC.url_matches(r"/matricula/login$"))
        return self.wait.until(EC.visibility_of_element_located((By.ID, "matricula"))).is_displayed()


class DisciplinasPage:
    def __init__(self, driver, base_url):
        self.driver, self.base_url = driver, base_url
        self.wait = WebDriverWait(driver, 5)

    def abrir(self):
        self.driver.get(f"{self.base_url}/matricula/disciplinas")
        return self

    def esta_aberta(self):
        self.wait.until(EC.url_matches(r"/matricula/disciplinas$"))
        return self.wait.until(EC.visibility_of_element_located((By.ID, "tabela-disciplinas"))).is_displayed()

    def selecionar(self, codigos):
        for codigo in codigos:
            campo = self.wait.until(EC.element_to_be_clickable((By.ID, f"chk-{codigo}")))
            if not campo.is_selected():
                campo.click()

    def confirmar(self):
        botao = self.wait.until(EC.element_to_be_clickable((By.ID, "btn-confirmar")))
        botao.click()
        self.wait.until(EC.staleness_of(botao))

    def mensagem_erro(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "mensagem-erro"))).text

    def vagas(self):
        self.wait.until(EC.visibility_of_element_located((By.ID, "tabela-disciplinas")))
        return {
            linha.get_attribute("data-testid").removeprefix("disc-"):
                int(linha.find_element(By.CSS_SELECTOR, ".vagas").text)
            for linha in self.driver.find_elements(By.CSS_SELECTOR, "#tabela-disciplinas tr[data-testid]")
        }


class ComprovantePage:
    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 5)

    def mensagem_sucesso(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "mensagem-sucesso"))).text

    def numero(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "comprovante"))).text

    def disciplinas(self):
        texto = self.wait.until(EC.visibility_of_element_located((By.ID, "disciplinas-matriculadas"))).text
        return [codigo.strip() for codigo in texto.split(",")]
