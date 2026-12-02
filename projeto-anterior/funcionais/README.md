# Testes funcionais — Mini-Prontuário

Proposta de 12 casos (CT01, CT02, CT03, CT04, CT05, CT09, CT10, CT11, CT12, CT15, CT16 e CT19), com Selenium + pytest, organizada como nos pacotes A/B. O código da aplicação não é alterado.

## Preparação (a partir da raiz do repositório)

Requer Python 3.11+, Node.js 22, npm e Google Chrome compatível com o Selenium. Instale as dependências:

```sh
cd projeto-anterior/projeto-base-camadas
npm ci
cd ../..
python -m pip install -r projeto-anterior/funcionais/requirements.txt
```

O servidor é iniciado automaticamente na porta 3000. Encerre qualquer instância já em execução antes de rodar. Não execute os testes em paralelo. A fixture cria uma cópia isolada da aplicação em `projeto-base-camadas/tmp/`, inicializa um SQLite próprio com schema e seed originais, restaura as cinco pessoas fictícias antes de cada teste e remove a cópia ao terminar. O banco e os uploads originais não são utilizados. Não é necessário executar `npm run db:reset` manualmente.

## Executar três vezes (PowerShell, na raiz do repositório)

```powershell
$env:HEADLESS = "1"
New-Item -ItemType Directory -Force resultados/projeto-anterior | Out-Null
foreach ($i in 1..3) {
    $env:TEST_RUN = "r$i"
    python -m pytest projeto-anterior/funcionais -v --html="resultados/projeto-anterior/funcionais-r$i.html" --self-contained-html --junitxml="resultados/projeto-anterior/funcionais-r$i.xml"
}
```

Linux/macOS:

```sh
mkdir -p resultados/projeto-anterior
for i in 1 2 3; do
  HEADLESS=1 TEST_RUN=r$i python -m pytest projeto-anterior/funcionais -v --html="resultados/projeto-anterior/funcionais-r$i.html" --self-contained-html --junitxml="resultados/projeto-anterior/funcionais-r$i.xml"
done
```

Para ver a janela do Chrome, omita HEADLESS ou defina `HEADLESS=0`. Opcionalmente, configure `CHROME_BINARY` e `CHROMEDRIVER` para usar binários locais. `CI=1` configura o Chrome para ambiente de contêiner. Prints das falhas da fase de execução são guardados em `resultados/projeto-anterior/<TEST_RUN>/evidencias/`.

## Critérios e limitações

- A submissão é feita pelo botão real do formulário. Os campos de texto são preenchidos com `send_keys`. Somente os inputs nativos de data/hora recebem seu valor ISO pelo DOM, para evitar a dependência da máscara regional do Chrome; isso não testa o seletor de datas ou a digitação localizada. A validação HTML continua ativa.
- Em casos obrigatórios, o teste verifica `validity.valueMissing` e `validity.valid`, sem exigir uma mensagem dependente do idioma do navegador. Compara também a lista visual e o estado persistido por GET da API.
- A API é usada apenas para verificações complementares, não para executar o cadastro avaliado. Não há esperas fixas nas interações Selenium; o polling de inicialização do servidor é separado.
- As três execuções e seus resultados devem ser registrados na matriz após a execução real; nenhum resultado funcional foi presumido. Os casos dependem do schema/seed atuais.
- `npm ci` requer acesso ao registro ou cache de dependências. O Selenium Manager pode precisar de internet na primeira execução para obter o driver.
