# Registro de ocorrências — Trabalho 2

Os relatórios finais e os registros históricos são mantidos separadamente na análise. As imagens nas pastas local/r1/r2/r3 de projeto-anterior correspondem a tentativas anteriores às execuções finais; não indicam falhas nos XML finais.

| ID | Passos e esperado | Obtido / evidência | Tratamento e situação |
|---|---|---|---|
| DEF01 | Abrir paciente, preencher atendimento, clicar em Adicionar atendimento. O botão deve receber o clique. | CT09, CT10, CT11, CT12, CT15 e CT16: ElementClickInterceptedException; `diagnostico/erros_testes.txt` e capturas históricas em `projeto-anterior/local/evidencias/`. | Rolagem explícita antes do clique nativo; commit `906ee6d`. Reteste final 36/36 aprovado. |
| DEF02 | Executar a suíte do projeto anterior três vezes seguidas. Esperado: servidor isolado disponível em todas. | Mensagem relatada pela equipe: Porta 3000 ocupada. Não há log específico anexado; TIME_WAIT é hipótese, não confirmação. | SO_REUSEADDR na verificação da porta; commit `8ee09fe`. Três relatórios finais completos, sem erros. |
| DEF03 | Cadastrar em Maria, selecionar João e voltar a Maria. Esperado: histórico correspondente. | CT15: ElementClickInterceptedException no clique em João, coordenada (632, -103); `diagnostico/erro_ct15.txt` e `diagnostico/CT15-apos-cadastro.png`. | Reutilização da rolagem explícita ao selecionar paciente; commit `77cb51a`. CT15 aprovado nas três execuções finais. |
| DEF04 | Exemplo A: realizar pedido completo; aguardar mensagem. | CT01: TimeoutException em carrinho_page.mensagem (r1); WebDriverException durante staleness_of (r2), mensagem Node with given id does not belong to the document. Evidências: `pacote-A/exemplo-1.html`, `pacote-A/exemplo-2.html`. | Oscilação observada; r3 aprovado. Causa raiz não estabelecida; sem correção específica comprovada. |
| DEF05 | Exemplo A: finalizar sem endereço; esperar rejeição. | CT02: TimeoutException em mensagem_erro na r2; `pacote-A/exemplo-2.html`. | r3 aprovado; investigar sincronização e estado em caso de recorrência. |
| DEF06 | Exemplo A: finalizar pedido e conferir carrinho vazio. | CT04: TimeoutException em mensagem na r2; `pacote-A/exemplo-2.html`. | r3 aprovado; causa raiz não estabelecida. |

DEF01–DEF03 são ocorrências de automação/infraestrutura; DEF04–DEF06 são oscilações de execução sem defeito funcional demonstrado. Não houve defeito de regra de negócio confirmado pelos resultados fornecidos. O relatório não declara inexistência de defeitos fora da cobertura.
