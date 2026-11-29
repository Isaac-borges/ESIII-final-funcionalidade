"""Desafio A — 10 casos funcionais. Executar isoladamente, com o sistema local."""
import json
import re
from urllib.request import Request, urlopen

import pytest
from selenium.webdriver.common.by import By

from pages.matricula_pages import LoginMatriculaPage, DisciplinasPage, ComprovantePage

ALUNO = "20260001"
SENHA = "senha123"  # Credencial fictícia do laboratório.
CINCO = ["ES3", "BD2", "PW2", "IHC", "EMP"]


def api(base_url, caminho, dados=None):
    """API utilizada para preparar o estado e conferir efeitos persistidos."""
    corpo = None if dados is None else json.dumps(dados).encode("utf-8")
    req = Request(base_url + caminho, data=corpo, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=10) as resposta:
        return resposta.status, json.load(resposta)


@pytest.fixture(autouse=True)
def sistema_zerado(base_url):
    status, _ = api(base_url, "/api/admin/reset", {})
    assert status == 200


def preparar_matricula(base_url, aluno, codigos):
    status, dados = api(base_url, "/api/matriculas", {"aluno": aluno, "disciplinas": codigos})
    assert status == 201
    return dados


def entrar(driver, base_url, aluno=ALUNO):
    LoginMatriculaPage(driver, base_url).abrir().entrar(aluno, SENHA)
    oferta = DisciplinasPage(driver, base_url)
    assert oferta.esta_aberta()
    return oferta


def confirmar_sucesso(driver, oferta, codigos):
    """Verifica R7: mensagem, comprovante, disciplinas e desconto exato das vagas."""
    antes = oferta.vagas()
    oferta.selecionar(codigos)
    oferta.confirmar()
    comprovante = ComprovantePage(driver)
    assert comprovante.mensagem_sucesso() == "Matrícula realizada com sucesso!"
    assert re.fullmatch(r"COMP-[0-9]{6}", comprovante.numero())
    assert sorted(comprovante.disciplinas()) == sorted(codigos)
    oferta.abrir()
    assert oferta.esta_aberta()
    assert oferta.vagas() == {
        codigo: vagas - int(codigo in codigos) for codigo, vagas in antes.items()
    }


def confirmar_rejeicao(oferta, codigos, mensagem):
    antes = oferta.vagas()
    oferta.selecionar(codigos)
    oferta.confirmar()
    assert oferta.esta_aberta()
    assert oferta.mensagem_erro() == mensagem
    assert oferta.vagas() == antes


def test_a01_login_valido(driver, base_url):
    assert entrar(driver, base_url).esta_aberta()


def test_a02_login_invalido(driver, base_url):
    login = LoginMatriculaPage(driver, base_url).abrir()
    login.entrar(ALUNO, "senha-incorreta")
    assert login.mensagem_erro() == "Matrícula ou senha inválidas."
    assert login.esta_aberta()
    assert not driver.find_elements(By.ID, "tabela-disciplinas")
    DisciplinasPage(driver, base_url).abrir()
    assert login.esta_aberta()


def test_a03_acesso_sem_login(driver, base_url):
    DisciplinasPage(driver, base_url).abrir()
    assert LoginMatriculaPage(driver, base_url).esta_aberta()
    assert not driver.find_elements(By.ID, "tabela-disciplinas")


@pytest.mark.parametrize("codigos,mensagem", [
    pytest.param([], "Selecione ao menos uma disciplina.", id="A04-zero"),
    pytest.param(CINCO + ["MOB"], "Máximo de 5 disciplinas por semestre.", id="A07-seis"),
    pytest.param(["ES3", "RED"], "Choque de horário entre disciplinas selecionadas.", id="A08-choque"),
])
def test_rejeicao_selecao(driver, base_url, codigos, mensagem):
    oferta = entrar(driver, base_url)
    confirmar_rejeicao(oferta, codigos, mensagem)
    # Se a rejeição tivesse criado matrícula indevida, a nova tentativa seria bloqueada.
    confirmar_sucesso(driver, oferta, ["BD2"])


@pytest.mark.parametrize("codigos", [
    pytest.param(["ES3"], id="A05-uma"),
    pytest.param(CINCO, id="A06-cinco"),
])
def test_matricula_valida(driver, base_url, codigos):
    confirmar_sucesso(driver, entrar(driver, base_url), codigos)


def test_a09_disciplina_sem_vagas(driver, base_url):
    for numero in range(2, 7):
        preparar_matricula(base_url, f"2026{numero:04d}", ["MOB"])
    oferta = entrar(driver, base_url)
    assert oferta.vagas()["MOB"] == 0
    confirmar_rejeicao(oferta, ["MOB"], "Vagas esgotadas: MOB.")
    confirmar_sucesso(driver, oferta, ["BD2"])


def test_a10_matricula_duplicada(driver, base_url):
    original = preparar_matricula(base_url, ALUNO, ["ES3"])
    oferta = entrar(driver, base_url)
    confirmar_rejeicao(oferta, ["BD2"], "Aluno já possui matrícula neste semestre.")
    status, atual = api(base_url, f"/api/matriculas/{original['id']}/comprovante")
    assert status == 200
    assert atual == original
