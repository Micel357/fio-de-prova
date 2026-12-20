# Fundamentos de segurança

Uma **vulnerabilidade** é uma fraqueza em um sistema ou processo. Uma **ameaça** é um evento ou agente capaz de causar dano. Avalie o **risco** combinando a probabilidade desse dano no contexto com o impacto esperado. Diferencie a gravidade potencial da confiança na evidência.

## Tríade CIA

| Objetivo | Pergunta | Controle |
|---|---|---|
| Confidencialidade | Quem pode ler? | Privilégio mínimo |
| Integridade | Como preservar a exatidão? | Validação e revisão de alterações |
| Disponibilidade | Como manter o serviço acessível? | Redundância e restauração testada |

Use controles preventivos, como parâmetros em consultas, detectivos, como registros de auditoria, e corretivos, como restauração validada. Reavalie o risco residual após conferir o controle. Um alerta isolado pode ter causa legítima.
