"""Page Object do painel de atendimentos dentro da lista de pacientes."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
from .pacientes_page import preencher_data


class AtendimentosPage:
    PAINEL = (By.ID, "patient-detail")
    SALVAR = (By.ID, "save-encounter")
    FEEDBACK = (By.ID, "encounter-feedback")
    ITENS = (By.CSS_SELECTOR, "#encounter-list [data-encounter-id]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10, ignored_exceptions=(StaleElementReferenceException,))

    def selecionar(self, paciente_id):
        card = (By.CSS_SELECTOR, f'[data-patient-id="{paciente_id}"]')
        self.wait.until(EC.element_to_be_clickable(card)).click()
        self.wait.until(EC.element_to_be_clickable(self.SALVAR))
        return self

    def clicar(self, seletor):
        """Centraliza o elemento na área visível antes do clique nativo."""
        elemento = self.wait.until(EC.element_to_be_clickable(seletor))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'});",
            elemento,
        )
        self.wait.until(EC.element_to_be_clickable(seletor)).click()

    def cadastrar(self, data, queixa, notas=""):
        preencher_data(self.driver, self.wait.until(EC.visibility_of_element_located((By.ID, "encounter-date"))), data)
        for id_, valor in (("encounter-complaint", queixa), ("encounter-notes", notas)):
            campo = self.wait.until(EC.visibility_of_element_located((By.ID, id_)))
            campo.clear()
            if valor:
                campo.send_keys(valor)
        self.clicar(self.SALVAR)

    def campo_obrigatorio_invalido(self, id_):
        return self.wait.until(lambda d: d.execute_script("return arguments[0].validity.valueMissing && !arguments[0].validity.valid", d.find_element(By.ID, id_)))

    def mensagem_sucesso(self):
        self.wait.until(EC.text_to_be_present_in_element(self.FEEDBACK, "Atendimento cadastrado com sucesso."))
        return self.driver.find_element(*self.FEEDBACK).text

    def aguardar_quantidade(self, quantidade):
        self.wait.until(lambda d: len(d.find_elements(*self.ITENS)) == quantidade)

    def atendimentos(self):
        itens = []
        for item in self.driver.find_elements(*self.ITENS):
            p = item.find_elements(By.TAG_NAME, "p")
            itens.append((int(item.get_attribute("data-encounter-id")), p[0].text, p[1].text, p[2].text if len(p) > 2 else ""))
        return itens

    def titulo(self):
        return self.wait.until(EC.visibility_of_element_located((By.ID, "detail-title"))).text

    def paineis_abertos(self):
        return len(self.driver.find_elements(*self.PAINEL))

    def paciente_expandido(self):
        return [int(c.get_attribute("data-patient-id")) for c in self.driver.find_elements(By.CSS_SELECTOR, '[data-patient-id][aria-expanded="true"]')]

    def painel_abaixo_de(self, paciente_id):
        return bool(self.driver.find_elements(By.CSS_SELECTOR, f'[data-patient-id="{paciente_id}"] + #patient-detail'))
