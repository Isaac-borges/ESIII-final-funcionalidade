"""Page Object do cadastro e da lista de pacientes."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException


def preencher_data(driver, campo, valor):
    """Define o valor do input nativo, independente da máscara regional do Chrome.

    O envio e a validação continuam ocorrendo pelo formulário real.
    """
    driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles:true})); arguments[0].dispatchEvent(new Event('change', {bubbles:true}));", campo, valor)


class PacientesPage:
    CARDS = (By.CSS_SELECTOR, "#patient-list [data-patient-id]")
    ERRO = (By.CSS_SELECTOR, "#form-error-container .form-error")
    CADASTRAR = (By.CSS_SELECTOR, '#patient-form button[type="submit"]')

    def __init__(self, driver, base_url):
        self.driver, self.base_url = driver, base_url
        self.wait = WebDriverWait(driver, 10, ignored_exceptions=(StaleElementReferenceException,))

    def abrir(self, quantidade=5):
        self.driver.get(self.base_url)
        self.aguardar_quantidade(quantidade)
        return self

    def campo(self, nome):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, f'#patient-form [name="{nome}"]')))

    def cadastrar(self, nome, nascimento, cns):
        for chave, valor in (("name", nome), ("nationalId", cns)):
            campo = self.campo(chave)
            campo.clear()
            if valor:
                campo.send_keys(valor)
        preencher_data(self.driver, self.campo("birthDate"), nascimento)
        self.wait.until(EC.element_to_be_clickable(self.CADASTRAR)).click()

    def campo_obrigatorio_invalido(self, nome):
        return self.wait.until(lambda _: self.driver.execute_script(
            "return arguments[0].validity.valueMissing && !arguments[0].validity.valid", self.campo(nome)))

    def mensagem_erro(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERRO)).text

    def aguardar_quantidade(self, quantidade):
        self.wait.until(lambda d: len(d.find_elements(*self.CARDS)) == quantidade)

    def pacientes(self):
        return {int(card.get_attribute("data-patient-id")): (
            card.find_element(By.CLASS_NAME, "patient-card__name").text,
            card.find_element(By.CLASS_NAME, "patient-card__meta").text,
        ) for card in self.driver.find_elements(*self.CARDS)}
