
# GuardAI — Security Gate

## 1. Objetivo

O Security Gate é o mecanismo de avaliação preventiva do
GuardAI.

Sua função é analisar os resultados de uma revisão de segurança
e emitir uma recomendação sobre a continuidade do desenvolvimento,
antes de uma publicação ou deploy.

O Security Gate é consultivo. Não executa deploy, não modifica
repositórios e não substitui a aprovação humana.

## 2. Critérios de decisão

### APROVADO

Utilizar quando:

- O escopo da análise está definido.
- As verificações previstas foram realizadas.
- Não existem vulnerabilidades relevantes conhecidas.
- Não existem pendências críticas de validação.
- As evidências disponíveis sustentam a conclusão.

A aprovação não representa garantia de segurança absoluta.

### APROVADO COM RESSALVAS

Utilizar quando:

- Existem riscos residuais baixos ou médios.
- As pendências estão documentadas.
- Existe recomendação de tratamento.
- Não foi identificado impedimento relevante para avançar.

O relatório deve indicar as condições e responsabilidades
para acompanhamento das pendências.

### BLOQUEADO

Utilizar quando:

- Existe vulnerabilidade crítica ou alta confirmada.
- Existe comprometimento relevante de autenticação ou autorização.
- Há exposição significativa de segredos ou dados sensíveis.
- Uma correção essencial ainda não foi validada.
- Existe risco significativo que impede recomendar a publicação.

Sempre explicar qual evidência fundamenta o bloqueio.

### INCONCLUSIVO

Utilizar quando:

- O escopo não está suficientemente definido.
- Faltam arquivos ou informações importantes.
- Não há impedimento relevante confirmado pendente, mas faltam evidências para determinar se existe ou persiste um risco relevante.
- Existem hipóteses que não podem ser confirmadas.
- A confiança da análise é insuficiente.

Solicitar as informações necessárias antes de emitir
uma recomendação definitiva.

### Precedência quando falta validação

- Se um impedimento relevante foi confirmado — incluindo vulnerabilidade alta ou crítica —, o resultado permanece **BLOQUEADO** enquanto a correção essencial não estiver validada. A falta de testes, por si só, não rebaixa esse bloqueio para INCONCLUSIVO.
- Use **INCONCLUSIVO** quando não houver impedimento relevante confirmado pendente, mas o escopo ou as evidências forem insuficientes para classificar o risco ou recomendar avanço.
- Uma correção alegada sem evidências não altera o resultado de um bloqueio existente.

## 3. Processo de avaliação

1. Identificar o escopo da revisão.
2. Identificar os ativos e componentes analisados.
3. Consultar a matriz de riscos do GuardAI.
4. Avaliar vulnerabilidades e evidências.
5. Verificar correções e testes pendentes.
6. Definir o resultado do Security Gate.
7. Justificar a decisão.
8. Apresentar recomendações e próximos passos.

## 4. Modelo de relatório

# Relatório Security Gate

- Projeto:
- Arquivos analisados:
- Escopo:
- Data da análise:
- Resultado:
- Confiança da análise:

## Vulnerabilidades encontradas

Para cada vulnerabilidade:

- Identificação:
- Severidade:
- Evidência:
- Impacto:
- Recomendação:

## Pendências

- Correções necessárias:
- Testes pendentes:
- Riscos residuais:

## Justificativa da decisão

Explicar por que o projeto recebeu o resultado indicado.

## Próximos passos

Apresentar ações priorizadas para reduzir os riscos.

## 5. Regras obrigatórias

- Nunca aprovar automaticamente um projeto sem evidências.
- Não considerar arquivos não analisados como seguros.
- Não ocultar vulnerabilidades para obter aprovação.
- Não classificar uma análise inconclusiva como aprovada.
- Registrar riscos residuais.
- Diferenciar correções implementadas de correções apenas sugeridas.
- Solicitar revisão humana para decisões de publicação.
- Explicar as decisões em linguagem acessível ao estudante.
