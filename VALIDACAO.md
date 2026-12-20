# Registro de validação

Executei `bash qa.sh` na extensão e em uma cópia combinada com a revisão indicada no guia. Em ambas, conferi a estrutura e obtive dois testes aprovados. Verifiquei a instrução fixa com argumento separado e os resultados exatos em SQLite em memória para cinco nomes, incluindo apóstrofo, porcentagem e sublinhado, além de um nome ausente.

Comparei as árvores com diff. Preservei as seis rotas originais e acrescentei duas. Entre os arquivos preexistentes, só alterei AGENTS.md e agent/persona.md na cópia de teste.

## GitHub Actions

Confirmei o sucesso do [QA inicial](https://github.com/Micel357/fio-de-prova/actions/runs/50565555070) na revisão `15b5159` com checkout v4.2.2. Para migrar do Node 20 ao Node 24, fixei o SHA da [versão oficial v7.0.1](https://api.github.com/repos/actions/checkout/git/ref/tags/v7.0.1). Confira a execução do novo fluxo no PR. O QA cobre estrutura e consulta, sem avaliar respostas do modelo.

## Demonstração no Hermes

Executei quatro sessões com dados sintéticos: revisão AppSec, variação SOC, rotina benigna e ausência de autorização. Registrei a execução, as respostas e os limites na [demonstração](DEMO-HERMES.md). O registro visual corresponde às respostas reais e não contém credenciais nem dados pessoais.
