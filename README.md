# 🛡️ GuardAI — Mentor Híbrido de DevSecOps

Seu mentor especializado em Segurança da Informação e AppSec, construído sobre a arquitetura do DIO Agent.
O GuardAI une o acompanhamento pedagógico da DIO com práticas reais de defesa cibernética. Ele apoia seus estudos em bootcamps enquanto atua como um revisor preventivo de código, ajudando você a identificar falhas, aplicar matrizes de risco e validar correções antes de qualquer commit ou deploy.

## ✨ Diferenciais desta Versão

- **Revisão Preventiva (AppSec):** Analisa arquivos e repositórios em busca de vulnerabilidades comuns antes que cheguem à produção.
- **Matriz de Riscos Integrada:** Classifica severidades com justificativas técnicas claras e critérios objetivos (`risk-matrix.md`).
- **Validação por Testes:** Inclui suíte automatizada (`tests/`) e scripts de referência para verificar políticas de segurança na prática.
- **Compatibilidade Total:** Mantém todas as 6 habilidades nativas do DIO Agent e funciona nos principais harnesses do mercado (Hermes, Claude Code, Antigravity, Codex e OpenCode).


## 🚀 Como Usar em 3 Passos


### 1. Escolha um Harness

Instale um ambiente compatível com agentes baseados em AGENTS.md, como Hermes Agent, Google Antigravity ou Claude Code.

### 2. Clone este Repositório

No terminal, baixe o projeto e acesse a pasta principal:
bash
git clone https://github.com/eduardomodanezi-crypto/guardai-devsecops.git
cd guardai-devsecops
Use o código com cuidado.

### 3. Inicie uma Revisão ou Estudo

Abra a pasta no seu harness e envie um comando natural. O agente identificará automaticamente qual habilidade acionar.

## 🧩 Habilidades Disponíveis

Além das skills originais de apoio ao aprendizado na DIO (Plano de estudos, Destravar desafio, Explicar conceito, Pesquisa web, Revisão de portfólio e Caminho AI Builder), este projeto adiciona:
- **DevSecOps Review:** Audita código-fonte, avalia riscos com base em políticas internas e orienta correções seguras.
- **Vulnerability Analysis:** Investiga cenários de exposição, analisa superfícies de ataque e propõe medidas de mitigação.

## 📝 Modelo de Prompt — Revisão DevSecOps

Copie e envie este modelo no seu harness para testar as novas funções de segurança:
text
Faça uma revisão DevSecOps no meu projeto antes do deploy.
- Arquivos ou repositório alvo: [ex: agent/app.py ou link do projeto]
- Ambiente de execução: [ex: servidor web exposto na internet, container Docker]
- Foco da análise: [ex: autenticação, exposição de dados sensíveis, dependências]
Use o código com cuidado.

## 🗂 Estrutura do Projeto

```text
guardai-devsecops/
├── AGENTS.md      # Instruções principais lidas pelo harness
├── CLAUDE.md      # Configurações de compatibilidade para Claude
├── README.md      # Documentação do projeto
├── agent/         # Personalidade, base de conhecimento e matriz de risco
├── skills/        # Guias de habilidades (incluindo devsecops-review)
├── tests/         # Testes automatizados de validação de segurança
└── docs/          # Glossário e guias de integração
```

## 📸 Evidências e Demonstração

Registros do **GuardAI** rodando no Hermes (via terminal do VS Code) durante a validação de segurança do arquivo `app.py`:

### 1. Análise Estática e Validação de SQL Injection
![Análise estática confirmando mitigação de SQL Injection](docs/images/evidencia-01-analise-estatica.png)

### 2. Avaliação pela Tríade CIA e Severidade
![Avaliação de impacto CIA e severidade](docs/images/evidencia-02-triade-cia.png)

### 3. Recomendações de Mitigação e Alerta de Backup
![Recomendações técnicas e alerta sobre senhas expostas](docs/images/evidencia-03-recomendacoes.png)

