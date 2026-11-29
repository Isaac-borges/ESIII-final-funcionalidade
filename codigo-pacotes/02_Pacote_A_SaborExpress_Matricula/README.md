# Kit – Testes Funcionais (Engenharia de Software III)

Pacote A do material das aulas e dos trabalhos práticos de **testes de desempenho** (carga, estresse, pico)
e **testes de funcionalidades automatizados** (Selenium / Playwright), em Python e Java.

## 1. Suba o sistema-alvo (obrigatório para tudo)

```bash
cd app
pip install -r requirements.txt
python app.py            # http://localhost:5000
```

Dois módulos no mesmo servidor:

| Módulo | Web | API | Usuários |
|---|---|---|---|
| Sabor Express (lanchonete) | `/login` | `/api/cardapio`, `/api/pedidos`, `/api/relatorio/vendas` | `aluno` / `123456` |
| Matrícula Acadêmica | `/matricula/login` | `/api/disciplinas`, `/api/matriculas` | `20260001`…`20260200` / `senha123` |

`POST /api/admin/reset` zera pedidos, matrículas e vagas. Use antes de cada execução.

> Só faça testes de carga contra este sistema local ou contra sistemas seus.
> Teste de carga em site de terceiros pode derrubá-lo e é tratado como ataque.

## 2. Pastas

| Pasta | Conteúdo | Como rodar |
|---|---|---|
| `aula1-desempenho/python` | Exemplo Locust | `pip install locust` → `locust -f locustfile.py --host http://localhost:5000` |
| `aula1-desempenho/java` | Exemplo Gatling (Maven) | `mvn gatling:test` |
| `aula2-funcionalidades/python` | Selenium + pytest + Page Objects | `pip install selenium pytest` → `pytest -v` |
| `aula2-funcionalidades/java` | Selenium + JUnit 5 + Page Objects | `mvn test` (ou `mvn test -Dheadless=true`) |
| `aula2-funcionalidades/python-playwright` | Mesmo teste em Playwright | `pip install pytest-playwright && playwright install chromium` → `pytest` |
| `trabalho1-desempenho/solucao-professor` | Situação resolvida do Trabalho 1 | `TIPO_TESTE=carga locust -f locustfile.py --host http://localhost:5000 --headless` / `mvn gatling:test -Dtipo=estresse` |
| `trabalho2-funcionalidades/solucao-professor` | Situação resolvida do Trabalho 2 | `pytest -v` / `mvn test` |
| `trabalho1-desempenho/desafio-matricula` | **Desafio A do Trabalho 1** (esqueletos para completar) | ver comentários no topo dos arquivos |
| `trabalho2-funcionalidades/desafio-matricula` | **Desafio A do Trabalho 2** (esqueletos para completar) | ver comentários no topo dos arquivos |

Variáveis úteis (Python/Selenium): `HEADLESS=1` (sem janela), `BASE_URL=...`, `CI=1` (contêiner/pipeline).
No Windows PowerShell: `$env:HEADLESS="1"; pytest -v`.

## 3. Requisitos

- Python 3.10+
- JDK 17+ e Maven 3.9+ (somente para quem escolher Java)
- Google Chrome (o Selenium Manager baixa o driver automaticamente)

> O que fazer em cada trabalho está descrito no `00_LEIA-ME_Guia_do_Aluno.pdf`, na raiz do pacote.
