"""Transição de estado e posicionamento do painel."""
from pages.pacientes_page import PacientesPage
from pages.atendimentos_page import AtendimentosPage


def test_ct19_alternancia_pacientes(driver, base_url, consultar_api):
    PacientesPage(driver, base_url).abrir()
    pagina = AtendimentosPage(driver)
    assert pagina.paineis_abertos() == 0
    antes = {i: consultar_api(f"/api/patients/{i}/encounters") for i in (1, 2)}
    pagina.selecionar(1)
    assert pagina.paineis_abertos() == 1
    assert pagina.paciente_expandido() == [1]
    assert pagina.painel_abaixo_de(1)
    assert pagina.titulo() == "Atendimentos — Maria da Conceicao Silva"
    assert [item[1] for item in pagina.atendimentos()] == ["Retorno - cefaleia", "Cefaleia ha tres dias"]
    pagina.selecionar(2)
    assert pagina.paineis_abertos() == 1
    assert pagina.paciente_expandido() == [2]
    assert pagina.painel_abaixo_de(2)
    assert pagina.titulo() == "Atendimentos — Joao Pedro Alves Santos"
    assert [item[1] for item in pagina.atendimentos()] == ["Dor lombar apos esforco"]
    assert {i: consultar_api(f"/api/patients/{i}/encounters") for i in (1, 2)} == antes
