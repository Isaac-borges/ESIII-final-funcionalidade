"""Page Objects do portal de Matrícula Acadêmica - DESAFIO A (complete).

Telas: /matricula/login, /matricula/disciplinas e o comprovante.
Localizadores disponíveis (inspecione com F12 para confirmar):
  login:        #matricula, #senha, #btn-entrar, #mensagem-erro
  disciplinas:  #tabela-disciplinas, #chk-<CODIGO> (ex.: #chk-ES3), #btn-confirmar,
                #mensagem-erro, [data-testid='disc-<CODIGO>'] .vagas
  comprovante:  #mensagem-sucesso, #comprovante, #disciplinas-matriculadas
Modelo: ../../../solucao-professor/python/pages/
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginMatriculaPage:
    def __init__(self, driver, base_url):
        self.driver, self.base_url = driver, base_url
        self.wait = WebDriverWait(driver, 5)

    def abrir(self):
        self.driver.get(f"{self.base_url}/matricula/login")
        return self

    # TODO: entrar(matricula, senha) e mensagem_erro()


# TODO: class DisciplinasPage  (selecionar disciplinas, confirmar, ler vagas e mensagem de erro)
# TODO: class ComprovantePage  (mensagem de sucesso, número do comprovante, disciplinas)
