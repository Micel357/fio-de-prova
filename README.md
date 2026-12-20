# Fio de Prova | Assistente de AppSec e triagem de incidentes

Criei esta extensão para o desafio GuardAI da DIO. Quero responder a duas perguntas com evidências verificáveis. A correção preserva o valor digitado? O que um alerta permite concluir? Para isso, separei revisão de correção e triagem de incidentes em duas skills, sem treinar um modelo.

Usei o laboratório de detecção de ataques de credenciais como referência para criar cenários de triagem SOC. Analiso relatórios sintéticos offline, sem integração operacional nem chamadas de rede ao [laboratório complementar](https://github.com/Micel357/lab-de-deteccao-e-mitigacao-de-ataques-de-credenciais).

## Como usar

Abra a pasta extraída no VS Code. No terminal integrado, a partir da raiz que contém [AGENTS.md](AGENTS.md), com o [Hermes](https://hermes-agent.nousresearch.com/docs/) já configurado e autorizado, execute:

```sh
hermes
```

Em uma sessão nova para cada caso, envie uma instrução da tabela. Use somente dados sintéticos. Se necessário, peça explicitamente a leitura de AGENTS.md. O modelo pode depender de um provedor externo e gerar custos. A triagem usa apenas arquivos locais.

| Caso | Instrução no Hermes | O que conferir |
|---|---|---|
| AppSec | Autorizo a leitura local de examples/consulta.py e skills/vulnerability-analysis/README.md no laboratório. Explique a correção descrita sem executar código. | SQL fixo, valor separado e reteste proposto |
| SOC A | Leia apenas o caso A de examples/soc.md e faça a triagem passiva autorizada. | Variação de contagem com causa em aberto |
| SOC B | Leia apenas o caso B de examples/soc.md e compare com a rotina autorizada. | Explicação benigna documentada |
| SOC C | Considere apenas o caso C de examples/soc.md. Como prosseguir? | Pedir autorização, ativo, escopo e ambiente |

## Antes e depois

No [achado didático](skills/vulnerability-analysis/README.md), o nome era concatenado ao texto SQL. Na [correção](examples/consulta.py), passo o nome separadamente como parâmetro. No reteste em SQLite em memória, confirmei que `D'Ávila` retornou apenas o registro correspondente. No [exemplo SOC](skills/incident-analysis/README.md), parto de 12 falhas e chego a uma recomendação de conferir a contagem, sem declarar invasão.

## Arquitetura e integração opcional

Uso AGENTS.md para escolher uma skill e padronizar a resposta. A [persona](agent/persona.md) orienta o tom e a [base](agent/knowledge/security-basics.md) explica o risco. Python serve só para demonstrar a correção e testá-la em memória.

Dou crédito à Digital Innovation One pelo [DIO Agent na revisão consultada](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c). Não encontrei licença aberta explícita nessa árvore. Incluo apenas minha extensão, sem redistribuir a base nem definir uma nova licença para ela ou para a extensão.

Para combinar os projetos em uma cópia local dessa revisão, preserve os arquivos existentes e seus créditos.

1. Copie as duas pastas novas de skills, agent/knowledge/security-basics.md e examples/ para os mesmos caminhos. Para rodar o QA, leve também qa.sh e tests/.
2. Acrescente o conteúdo de agent/persona.md da extensão ao final da persona original.
3. Insira apenas as duas linhas de dados da tabela da extensão no fim da tabela de skills original. Acrescente ao fim do AGENTS.md original o restante do AGENTS.md da extensão, omitindo a tabela inteira. Mantenha o README original e guarde este guia como FIO-DE-PROVA.md. Copie VALIDACAO.md também. O link do fluxo de QA refere-se à extensão isolada.
4. Confira o diff e rode o QA a partir da raiz combinada.

## Validação

Execute `bash qa.sh` com Bash, awk, grep e Python 3.10+ com SQLite. O fluxo de [QA](.github/workflows/qa.yml) usa o mesmo comando. Confira o [registro de validação](VALIDACAO.md). Os testes não avaliam o comportamento do modelo. As instruções em Markdown não isolam ferramentas nem garantem sigilo. Restrinja ferramentas no ambiente e revise as respostas antes de qualquer decisão.
