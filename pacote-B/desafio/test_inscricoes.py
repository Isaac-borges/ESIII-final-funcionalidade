"""Desafio B — 12 casos funcionais. Execute em sequência, nunca em paralelo."""
import json
from urllib.request import Request, urlopen

import pytest

from pages.inscricoes_page import InscricoesPage

BASE_URL = "http://127.0.0.1:8000"
NOME = "Ana Teste"
EMAIL = "ana@example.com"
ERRO_NOME = "Nome deve ter de 3 a 60 caracteres"


def api(caminho, dados=None):
    corpo = None if dados is None else json.dumps(dados).encode("utf-8")
    req = Request(BASE_URL + caminho, data=corpo, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=10) as resposta:
        return resposta.status, json.load(resposta)


@pytest.fixture(autouse=True)
def sistema_zerado():
    status, _ = api("/api/reset", {})
    assert status == 200


def preparar(nome, email, curso=1):
    status, dados = api("/api/inscricoes", {"nome": nome, "email": email, "curso": curso})
    assert status == 201
    return dados


def persistidas():
    status, dados = api("/api/inscricoes")
    assert status == 200
    return {
        item["id"]: (item["nome"], item["email"], item["curso"])
        for item in dados["itens"]
    }


def abrir(driver):
    pagina = InscricoesPage(driver, BASE_URL).abrir()
    pagina.aguardar_quantidade(len(persistidas()))
    return pagina


def sucesso(pagina, nome, email, curso, anteriores):
    pagina.inscrever(nome, email, str(curso))
    assert pagina.mensagem_sucesso() == "Inscrição realizada"
    pagina.aguardar_quantidade(len(anteriores) + 1)
    atuais = pagina.inscricoes()
    assert all(atuais.get(i) == dados for i, dados in anteriores.items())
    novos = {i: dados for i, dados in atuais.items() if i not in anteriores}
    assert list(novos.values()) == [(nome.strip(), email.strip().casefold(), curso)]
    assert persistidas() == atuais
    return atuais


def rejeicao(pagina, nome, email, curso, mensagem):
    antes = pagina.inscricoes()
    assert persistidas() == antes
    pagina.inscrever(nome, email, curso)
    assert pagina.mensagem_erro() == mensagem
    assert pagina.inscricoes() == antes
    # A lista não é atualizada no caminho de erro; confira também o estado persistido.
    assert persistidas() == antes


def test_b01_inscricao_valida(driver):
    pagina = abrir(driver)
    sucesso(pagina, NOME, EMAIL, 1, {})


def test_b02_mesmo_email_outro_curso(driver):
    preparar(NOME, EMAIL, 1)
    pagina = abrir(driver)
    antes = pagina.inscricoes()
    sucesso(pagina, NOME, EMAIL, 2, antes)


@pytest.mark.parametrize("nome,email,curso,mensagem", [
    pytest.param("", EMAIL, "1", ERRO_NOME, id="B03-nome-vazio"),
    pytest.param(NOME, "ana@teste", "1", "E-mail inválido", id="B04-email-invalido"),
    pytest.param(NOME, EMAIL, "", "Curso obrigatório", id="B05-curso-ausente"),
    pytest.param("An", EMAIL, "1", ERRO_NOME, id="B06-nome-2"),
    pytest.param("A" * 61, EMAIL, "1", ERRO_NOME, id="B09-nome-61"),
])
def test_campos_invalidos(driver, nome, email, curso, mensagem):
    rejeicao(abrir(driver), nome, email, curso, mensagem)


@pytest.mark.parametrize("nome", [
    pytest.param("Ana", id="B07-nome-3"),
    pytest.param("A" * 60, id="B08-nome-60"),
])
def test_limites_validos_nome(driver, nome):
    sucesso(abrir(driver), nome, EMAIL, 1, {})


def test_b10_inscricao_duplicada(driver):
    preparar(NOME, EMAIL)
    rejeicao(abrir(driver), NOME, " ANA@EXAMPLE.COM ", "1", "Inscrição já existente")


def test_b11_curso_lotado(driver):
    preparar("Ana Teste", "ana@example.com")
    preparar("Bruno Teste", "bruno@example.com")
    rejeicao(abrir(driver), "Carla Teste", "carla@example.com", "1", "Curso sem vagas")


def test_b12_cancelamento_libera_vaga(driver):
    primeira = preparar("Ana Teste", "ana@example.com")
    preparar("Bruno Teste", "bruno@example.com")
    pagina = abrir(driver)
    antes = pagina.inscricoes()
    assert len(antes) == 2
    pagina.cancelar(primeira["id"])
    assert pagina.mensagem_sucesso() == "Inscrição cancelada"
    pagina.aguardar_quantidade(1)
    restantes = {i: dados for i, dados in antes.items() if i != primeira["id"]}
    assert pagina.inscricoes() == restantes
    assert persistidas() == restantes
    sucesso(pagina, "Carla Teste", "carla@example.com", 1, restantes)
