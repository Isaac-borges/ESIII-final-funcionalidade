"""Page Object da interface de inscrições em minicursos."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class InscricoesPage:
    def __init__(self, driver, base_url):
        self.driver, self.base_url = driver, base_url
        self.wait = WebDriverWait(driver, 5)

    def abrir(self):
        self.driver.get(f"{self.base_url}/inscricoes")
        self.wait.until(EC.visibility_of_element_located((By.ID, "nome")))
        return self

    def inscrever(self, nome, email, curso):
        for seletor, valor in [("nome", nome), ("email", email)]:
            campo = self.wait.until(EC.visibility_of_element_located((By.ID, seletor)))
            campo.clear()
            campo.send_keys(valor)
        Select(self.wait.until(EC.visibility_of_element_located((By.ID, "curso")))).select_by_value(curso)
        self.wait.until(EC.element_to_be_clickable((By.ID, "confirmar"))).click()

    def mensagem_erro(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "erro"))).text

    def mensagem_sucesso(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "sucesso"))).text

    def aguardar_quantidade(self, quantidade):
        self.wait.until(lambda driver: len(driver.find_elements(By.CSS_SELECTOR, "#lista li")) == quantidade)

    def inscricoes(self):
        """Mapeia IDs às informações visíveis de cada inscrição."""
        resultado = {}
        for linha in self.driver.find_elements(By.CSS_SELECTOR, "#lista li"):
            identificador = int(linha.get_attribute("data-id"))
            nome, email, curso = linha.text.split(" / ", 2)
            resultado[identificador] = (nome, email, int(curso.split()[1]))
        return resultado

    def cancelar(self, identificador):
        seletor = (By.CSS_SELECTOR, f'[data-testid="cancelar-{identificador}"]')
        self.wait.until(EC.element_to_be_clickable(seletor)).click()
