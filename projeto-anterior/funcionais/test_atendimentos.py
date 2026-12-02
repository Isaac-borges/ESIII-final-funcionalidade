"""Seis casos: cadastro, obrigatórios, observações, vínculo e persistência."""
import pytest
from pages.pacientes_page import PacientesPage
from pages.atendimentos_page import AtendimentosPage

DATA = "2026-12-01T09:30"
QUEIXA = "Dor de cabeça - teste"
NOTAS = "Atendimento fictício de teste"
SUCESSO = "Atendimento cadastrado com sucesso."


def abrir(driver, base_url, paciente=1):
    PacientesPage(driver, base_url).abrir()
    return AtendimentosPage(driver).selecionar(paciente)


def persistidos(api, paciente=1):
    return api(f"/api/patients/{paciente}/encounters")


def salvar(pagina, api, notas=NOTAS):
    anteriores = pagina.atendimentos()
    anteriores_api = persistidos(api)
    pagina.cadastrar(DATA, QUEIXA, notas)
    assert pagina.mensagem_sucesso() == SUCESSO
    pagina.aguardar_quantidade(len(anteriores) + 1)
    atuais = pagina.atendimentos()
    assert atuais[1:] == anteriores
    novo_id = atuais[0][0]
    assert atuais[0] == (novo_id, QUEIXA, "01/12/2026 às 09:30", notas)
    assert persistidos(api) == [{"id": novo_id, "patientId": 1,
        "startedAt": DATA, "chiefComplaint": QUEIXA, "notes": notas or None}, *anteriores_api]
    return atuais


def test_ct09_atendimento_valido(driver, base_url, consultar_api):
    salvar(abrir(driver, base_url), consultar_api)


@pytest.mark.parametrize("campo,data,queixa", [
    pytest.param("encounter-date", "", QUEIXA, id="CT10-sem-data"),
    pytest.param("encounter-complaint", DATA, "", id="CT11-sem-queixa"),
])
def test_campos_obrigatorios(driver, base_url, consultar_api, campo, data, queixa):
    pagina = abrir(driver, base_url)
    antes = pagina.atendimentos()
    antes_api = persistidos(consultar_api)
    pagina.cadastrar(data, queixa, NOTAS)
    assert pagina.campo_obrigatorio_invalido(campo)
    assert pagina.atendimentos() == antes
    assert persistidos(consultar_api) == antes_api


def test_ct12_observacoes_opcionais(driver, base_url, consultar_api):
    salvar(abrir(driver, base_url), consultar_api, notas="")


def test_ct15_associacao_ao_paciente(driver, base_url, consultar_api):
    pagina = abrir(driver, base_url)
    outros_antes = {i: persistidos(consultar_api, i) for i in range(2, 6)}
    salvar(pagina, consultar_api)
    pagina.selecionar(2)
    assert pagina.titulo() == "Atendimentos — Joao Pedro Alves Santos"
    assert pagina.atendimentos() == [(outros_antes[2][0]['id'], "Dor lombar apos esforco", "29/07/2026 às 10:05", "Repouso relativo e analgesia.")]
    assert {i: persistidos(consultar_api, i) for i in range(2, 6)} == outros_antes
    pagina.selecionar(1)
    assert pagina.atendimentos()[0][1] == QUEIXA


def test_ct16_persistencia_atendimento(driver, base_url, consultar_api):
    pagina = abrir(driver, base_url)
    esperados = salvar(pagina, consultar_api)
    antes_api = persistidos(consultar_api)
    driver.refresh()
    PacientesPage(driver, base_url).aguardar_quantidade(5)
    assert pagina.paineis_abertos() == 0
    pagina.selecionar(1)
    assert pagina.atendimentos() == esperados
    assert persistidos(consultar_api) == antes_api
