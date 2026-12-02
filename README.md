# Engenharia de Software III — Trabalho 2: Testes Funcionais

Instituto Federal do Piauí (IFPI) · Professor: Helcio

| Integrante | Contribuição |
|---|---|
| Paulo Gabriel Pereira e Silva | Trabalho 1 — Testes de Desempenho |
| Isaac Borges Laranjeira | Trabalho 2 — Testes Funcionais |

## Escopo e resultados

Automação em Python, Selenium e pytest: exemplo A (5), desafio A (10), exemplo B (2), desafio B (12) e Mini-Prontuário (12). Os 41 casos foram executados três vezes: 119 aprovações, 3 falhas e 1 erro, em 123 resultados. Os desafios e o projeto anterior passaram em todas as repetições finais; o exemplo A oscilou (4/5, 2/5, 5/5). Consulte [resumo](resultados/resumo_execucoes.csv), [resultados por caso](resultados/resultados_por_caso.csv) e [ocorrências](resultados/defeitos.md).

## Ambiente e instalação (Linux)

Ambiente medido: 
- Debian GNU/Linux 13.8 (trixie), x86_64
- Intel Core i3-N305, 8 núcleos/8 threads, 3,8 GHz
- RAM 8 GiB;  
- Python 3.13.5; 
- Node 24.22.0; 
- npm 11.19.1; 
- Chrome 158.0.8127.88; 
- Selenium 4.54.0; 
- pytest 9.2.0; 
- pytest-html 4.2.0; 

Na raiz do repositório:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r versoes_utilizadas.txt
(cd projeto-anterior/projeto-base-camadas && npm ci)
mkdir -p resultados/{pacote-A,pacote-B,projeto-anterior}
```

As portas 5000, 8000 e 3000 devem estar livres antes da inicialização dos respectivos servidores. Execute cada suíte separadamente, sem paralelismo, para evitar conflitos de estado e de importação de módulos `pages`.

## Pacote A

Em um terminal na raiz, com o ambiente ativado:

```bash
(cd codigo-pacotes/02_Pacote_A_SaborExpress_Matricula/app && python app.py)
```

Em outro terminal, na raiz e com o mesmo ambiente ativado:

```bash
for i in 1 2 3; do
  HEADLESS=1 python -m pytest pacote-A/exemplo -v --html="resultados/pacote-A/exemplo-$i.html" --self-contained-html
  HEADLESS=1 python -m pytest pacote-A/desafio -v --html="resultados/pacote-A/desafio-$i.html" --self-contained-html
done
```

O servidor roda em localhost:5000. O desafio usa reset via API e preparação de vagas e matrículas. Encerre o servidor ao terminar. Matriz: `pacote-A/desafio/matriz_casos.csv`.

## Pacote B

Em um terminal na raiz, com o ambiente ativado:

```bash
(cd codigo-pacotes/03_Pacote_B_Biblioteca_Minicursos && python app.py)
```

Em outro terminal:

```bash
for i in 1 2 3; do
  HEADLESS=1 python -m pytest pacote-B/exemplo -v --html="resultados/pacote-B/exemplo-$i.html" --self-contained-html
  HEADLESS=1 python -m pytest pacote-B/desafio -v --html="resultados/pacote-B/desafio-$i.html" --self-contained-html
done
```

O servidor roda em 127.0.0.1:8000. O desafio restaura inscrições via API antes de cada caso. Encerre o servidor ao terminar. Matriz: `pacote-B/desafio/matriz_casos.csv`.

## Projeto anterior — Mini-Prontuário

A fixture inicia o servidor isolado na porta 3000, copia o código para pasta temporária e usa banco SQLite exclusivo de teste com cinco pacientes fictícios. Não inicie o servidor manualmente. Execute na raiz:

```bash
for i in 1 2 3; do
  HEADLESS=1 TEST_RUN="r$i" python -m pytest projeto-anterior/funcionais -v \
    --html="resultados/projeto-anterior/funcionais-r$i.html" --self-contained-html \
    --junitxml="resultados/projeto-anterior/funcionais-r$i.xml"
done
```

Matriz: `projeto-anterior/funcionais/matriz_casos.csv`. Instruções adicionais: `projeto-anterior/funcionais/README.md`. Em caso de porta indisponível, consulte `ss -ltnp 'sport = :3000'`; encerre apenas um servidor que você iniciou.

## Organização da entrega

- `codigo-pacotes/`: sistemas-alvo e material de referência.
- `pacote-A/`, `pacote-B/`: exemplos, desafios, matrizes e automação.
- `projeto-anterior/`: aplicação e testes funcionais.
- `resultados/`: relatórios HTML/XML, capturas históricas, logs, consolidação e registro de ocorrências.
- `relatorio.pdf`: relatório de Trabalho 2.
- `ambiente.txt` e `versoes_utilizadas.txt`: ambiente e dependências.

Os comandos acima recriam relatórios nos mesmos caminhos; preserve uma cópia dos resultados originais antes de novos testes. Os relatórios desta entrega foram gerados pela equipe em 30/11/2026 (A e B) e 02/12/2026 (projeto anterior). As capturas históricas não devem ser confundidas com falhas nas rodadas finais. Os dados de teste são fictícios. Não versionar `.venv`, `node_modules`, bancos locais ou uploads.
