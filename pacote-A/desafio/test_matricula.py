"""
DESAFIO A - Trabalho 2: portal de Matrícula Acadêmica (Selenium + pytest)

Complete conforme o Guia do Aluno (Trabalho 2 > Desafio A): pelo menos 10 casos
especificados (R1 a R7) e pelo menos 8 automatizados aqui.

Sistema: python ../../../app/app.py   (http://localhost:5000/matricula/login)
Executar: pytest -v --html=relatorio.html     ($env:HEADLESS="1" para rodar sem janela)
"""
import pytest

from pages.matricula_pages import LoginMatriculaPage


@pytest.fixture(autouse=True)
def sistema_zerado(base_url):
    # TODO: chamar POST {base_url}/api/admin/reset antes de cada teste (urllib.request ou requests)
    pass


def test_ct01_login_valido(driver, base_url):
    LoginMatriculaPage(driver, base_url).abrir()
    # TODO: entrar com 20260001 / senha123 e verificar que a oferta abriu
    pytest.skip("caso ainda não implementado")


# TODO: demais casos (login inválido, acesso sem login, 0/1/5/6 disciplinas,
#       choque de horário, vagas esgotadas, matrícula repetida, vaga descontada...)
