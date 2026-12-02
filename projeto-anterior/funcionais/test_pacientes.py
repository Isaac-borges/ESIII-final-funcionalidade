"""Cinco casos: cadastro, obrigatórios e unicidade."""
import pytest
from pages.pacientes_page import PacientesPage

NOME = "Ana Teste"
NASC = "2000-05-15"
CNS = "700000000000099"


def test_ct01_cadastro_valido(driver, base_url, consultar_api):
    pagina = PacientesPage(driver, base_url).abrir()
    antes = pagina.pacientes()
    persistidos_antes = consultar_api("/api/patients")
    pagina.cadastrar(NOME, NASC, CNS)
    pagina.aguardar_quantidade(len(antes) + 1)
    atuais = pagina.pacientes()
    assert all(atuais.get(i) == v for i, v in antes.items())
    novos = {i: v for i, v in atuais.items() if i not in antes}
    assert list(novos.values()) == [(NOME, f"CNS {CNS} · ativo")]
    persistidos = consultar_api("/api/patients")
    novo_id = next(iter(novos))
    assert {p['id']: p for p in persistidos if p['id'] != novo_id} == {p['id']: p for p in persistidos_antes}
    assert next(p for p in persistidos if p['id'] == novo_id) == {
        "id": novo_id, "name": NOME, "birthDate": NASC,
        "nationalId": CNS, "active": True, "photoUrl": None,
    }


@pytest.mark.parametrize("campo,nome,nasc,cns", [
    pytest.param("name", "", NASC, CNS, id="CT02-sem-nome"),
    pytest.param("birthDate", NOME, "", CNS, id="CT03-sem-nascimento"),
    pytest.param("nationalId", NOME, NASC, "", id="CT04-sem-cns"),
])
def test_campos_obrigatorios(driver, base_url, consultar_api, campo, nome, nasc, cns):
    pagina = PacientesPage(driver, base_url).abrir()
    antes = pagina.pacientes()
    persistidos = consultar_api("/api/patients")
    pagina.cadastrar(nome, nasc, cns)
    assert pagina.campo_obrigatorio_invalido(campo)
    assert pagina.pacientes() == antes
    assert consultar_api("/api/patients") == persistidos


def test_ct05_cns_duplicado(driver, base_url, consultar_api):
    pagina = PacientesPage(driver, base_url).abrir()
    antes = pagina.pacientes()
    persistidos = consultar_api("/api/patients")
    pagina.cadastrar(NOME, NASC, "700000000000001")
    assert pagina.mensagem_erro() == "Ja existe um paciente com este CNS."
    assert pagina.pacientes() == antes
    assert consultar_api("/api/patients") == persistidos
