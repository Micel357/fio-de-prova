# Registro de validação

Executei `bash qa.sh` na extensão e em uma cópia combinada com a revisão indicada no guia. Em ambas, conferi a estrutura e obtive dois testes aprovados. Verifiquei a instrução fixa com argumento separado e os resultados exatos em SQLite em memória para cinco nomes, incluindo apóstrofo, porcentagem e sublinhado, além de um nome ausente.

Comparei as árvores com diff. Preservei as seis rotas originais e acrescentei duas. Entre os arquivos preexistentes, só alterei AGENTS.md e agent/persona.md na cópia de teste. Conferi o SHA de actions/checkout na [referência oficial v4.2.2](https://api.github.com/repos/actions/checkout/git/ref/tags/v4.2.2).

## Verificações pendentes

Não encontrei o executável Hermes no PATH. Não executei sessões de modelo, não gerei capturas e não publiquei nem rodei o fluxo hospedado.

1. Com Hermes configurado e uso autorizado, abra o terminal integrado na raiz, execute `hermes` e use cada linha da tabela do guia em sessão separada.
2. Confira a seleção da skill, os nove itens do formato quando aplicáveis e a distinção entre recomendação e execução. No caso C, espere uma pergunta de escopo antes de qualquer conclusão.
3. Capture somente o pedido sintético e a resposta real. Recorte caminhos, identificadores, configuração e qualquer dado sensível antes de compartilhar. Registre divergências.
4. Depois de eventual publicação autorizada, confira o resultado de QA na aba Actions.
