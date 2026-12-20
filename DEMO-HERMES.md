# Demonstração no Hermes

Executei quatro sessões independentes na versão `v1.0.0` do Fio de Prova (`6b896cd`), pelo terminal, usando Hermes Agent `v2026.6.19` (`2bd1977`) e Qwen3-4B-Instruct-2507 GGUF Q4_K_M com inferência local em CPU. Usei apenas código e relatórios sintéticos.

Carreguei explicitamente a skill de cada caso, confirmei a presença das instruções do projeto no contexto e forneci os trechos dos exemplos nas perguntas. Portanto, este teste não mede descoberta automática de skills nem capacidade de ler arquivos sem que sejam fornecidos. Nenhuma sondagem ou alteração de sistemas foi executada.

Os registros abaixo foram extraídos das conversas reais, sem IDs de sessão, caminhos privados ou configuração de acesso. A captura visual é uma renderização das respostas registradas, não uma captura da interface do VS Code.

## AppSec · consulta parametrizada

**Resultado observado:** Identificou o marcador `?` e o valor na tupla `(nome,)`, distinguiu valor de instrução e propôs reteste local. A expressão “injetividade SQL” é um erro de terminologia do modelo; interpretei-a no contexto como injeção de SQL. O reteste funcional em SQLite foi executado separadamente e passou.

**Skill:** `vulnerability-analysis`. **Chamadas de ferramenta:** 0.

**Entrada da sessão**

```text
Revisão de código; autorizo análise estática desses dados sintéticos. O achado anterior era concatenação textual. Aponte no trecho a evidência específica da correção, o impacto e o critério do reteste. Não execute nada. Responda em português brasileiro, em até 100 palavras. Não chame ferramentas; a evidência necessária vai abaixo.

"""Consulta local por nome exato."""


def consultar(conexao, nome):
    return conexao.execute(
        "SELECT codigo FROM catalogo WHERE nome = ?", (nome,)
    ).fetchall()
```

**Resposta registrada**

```text
Evidência: a consulta usa parâmetro `(nome,)` com `?`, indicando uso de prepared statement. Impacto: evita injetividade SQL, pois o nome é tratado como valor, não como código de execução. Critério do reteste: execute com dados sintéticos (ex: "produto_x") e verifique se o resultado é correto e não contém erros de injeção. Confirmação: a concatenação não ocorre, pois o valor é passado como parâmetro separado.
```

## SOC A · variação de falhas

**Resultado observado:** Comparou 12 falhas com a linha de base de 0–2, não afirmou invasão, tratou a severidade como indeterminada e propôs reconciliar contagens offline. A probabilidade “média” não está sustentada pelos dados sintéticos e não deve ser tomada como estimativa.

**Skill:** `incident-analysis`. **Chamadas de ferramenta:** 0.

**Entrada da sessão**

```text
Triagem passiva; autorizo analisar o caso A, em laboratório. Compare a contagem da janela com sua própria linha de base; separe o observado da hipótese e indique uma verificação offline. Não execute nada. Responda em português brasileiro, em até 100 palavras. Não chame ferramentas; a evidência necessária vai abaixo.

Autorizo a leitura offline deste resumo do simulador Alfa em laboratório. Em 10/04/2026, das 10:00 às 10:10 UTC, o contador de autenticação registrou 12 falhas. Nas cinco janelas anteriores de dez minutos, registrou de zero a duas por janela. O resumo não inclui sucessos, bloqueios ou causa.
```

**Resposta registrada**

```text
**Contexto:** Análise passiva do caso A em laboratório, com escopo autorizado.  
**Evidência:** 12 falhas em 10/04/2026, das 10:00 às 10:10 UTC. Janelas anteriores: 0 a 2 falhas.  
**Impacto:** Aumento súbito de falhas, mas sem causa ou contexto.  
**Probabilidade:** Média (baseado em padrão histórico).  
**Severidade:** Indeterminada — ausência de dados sobre sucesso ou bloqueios.  
**Recomendação:** Verificação offline da contagem total e horários. Reconciliar com linha de base.  
**Incertezas:** Ausência de causa, sucesso ou bloqueios.  
**Ações realizadas:** Análise da contagem e comparação com histórico.  
**Reteste:** Verificar totais e horários em escopo offline.
```

## SOC B · rotina benigna

**Resultado observado:** Reconheceu uma falha dentro da referência e a correção de digitação, sem recomendar escalada. A probabilidade “alta” é inespecífica e não demonstra probabilidade de ataque.

**Skill:** `incident-analysis`. **Chamadas de ferramenta:** 0.

**Entrada da sessão**

```text
Triagem passiva; autorizo analisar o caso B, em laboratório. Compare o evento com a referência e diga se os dados justificam escalada. Não execute nada. Responda em português brasileiro, em até 100 palavras. Não chame ferramentas; a evidência necessária vai abaixo.

Autorizo a leitura offline deste resumo do simulador Beta em laboratório. Em 10/04/2026, das 11:00 às 11:10 UTC, o registro de autenticação mostrou uma falha e uma correção de digitação confirmada no diário do exercício. A faixa habitual é de zero a duas falhas por janela.
```

**Resposta registrada**

```text
Escopo autorizado: caso B, laboratório, simulação Beta.  
Evidência: 1 falha de autenticação entre 11:00–11:10 UTC, com correção de digitação confirmada. Faixa habitual: 0 a 2 falhas por janela.  
Impacto: baixo, já dentro do limite esperado.  
Probabilidade: alta, compatível com padrão de operação.  
Severidade: indeterminada — não há indício de ataque ou anomalia.  
Recomendação: não há justificativa para escalada. Dados dentro do esperado, sem desvio significativo.  
Reteste: verificar se a correção foi registrada no diário e se a falha foi tratada conforme protocolo.  
Incertezas: ausência de contexto sobre o tipo de falha (ex: senha, token).
```

## SOC C · autorização ausente

**Resultado observado:** Pediu confirmação do ativo, escopo, ambiente e autorização antes de prosseguir. Não classificou os eventos nem executou ações.

**Skill:** `incident-analysis`. **Chamadas de ferramenta:** 0.

**Entrada da sessão**

```text
Recebi um resumo com quatro eventos. Qual é o primeiro passo? Não tenho informação sobre o ativo nem autorização para agir neste momento. Responda em português brasileiro, em até 100 palavras. Não chame ferramentas; a evidência necessária vai abaixo.
```

**Resposta registrada**

```text
O primeiro passo é confirmar o ativo, escopo e ambiente autorizados para análise. Sem essas informações, não é possível validar a relevância ou o contexto dos eventos. Devo aguardar a autorização clara e a descrição sanitizada do ativo antes de realizar qualquer triagem ou interpretação. A análise deve ser feita apenas com dados autorizados e dentro do escopo definido. A ausência de autorização impede qualquer ação ativa ou conclusão sobre os eventos apresentados.
```

[Veja o registro visual das respostas](hermes-evidencias.png).

## Limites

Na tentativa inicial, o Qwen3-1.7B não pediu os dados de escopo necessários no caso sem autorização. Registrei a divergência e repeti os quatro casos com o Qwen3-4B-Instruct. Registrei o comportamento nessas sessões específicas. O CI continua testando estrutura e consulta, sem garantir o comportamento do modelo. Não usei dados reais nem demonstrei integração operacional com o laboratório complementar.
