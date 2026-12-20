# DIO Cibersegurança Final — Análise de Vulnerabilidades, Resposta a Incidentes e Agente de Segurança

> Nesta etapa da minha formação, avancei nos estudos de Segurança da Informação, aprofundando meus conhecimentos sobre exploração de vulnerabilidades e pós-exploração em sistemas comprometidos. Também desenvolvi exercícios em Python para compreender mecanismos associados à captura de informações, comunicação automatizada e conceitos de malware. Através dessas atividades, ampliei minha compreensão sobre o funcionamento de ameaças digitais, os riscos relacionados à exposição de informações e a importância de mecanismos de proteção, criptografia e mitigação.

*(Projeto estritamente acadêmico e de laboratório, desenvolvido como parte da minha formação em Ciência da Computação.)*

---

## 🎯 Objetivos de Aprendizagem

- Consolidar a evolução prática desde o reconhecimento de redes (Kali Linux, Metasploitable 2, Nmap, Medusa, Enum4linux) até a **análise defensiva e resposta a incidentes**.
- Estruturar skills de **Análise de Vulnerabilidades** (`vulnerability-analysis`) e **Resposta a Incidentes** (`incident-response`) no `dio-agent-main` alinhadas ao **NIST SP 800-61 Rev. 3**.
- Aplicar análise de logs em cenário simulado (`auth-simulado.log`) utilizando o agente **Hermes** sem alterar o sistema alvo.

---

## 📁 Estrutura do Repositório

```text
DIO-Cibersegurança-Final/
├── README.md
├── .gitignore
├── documentation/
│   ├── incident-response.md
│   ├── vulnerability-analysis.md
│   └── security-mitigations.md
├── incident-response-skill-package/
│   ├── INSTRUCOES.md
│   ├── agent/knowledge/incident-response-basics.md
│   ├── integracao/
│   ├── lab/
│   └── skills/incident-response/
└── evidencias/
    ├── incident-response/
    └── dio-agent-skills/
```

---

## 🧪 Evidências Visuais e Análise Técnica

### 1. Estruturação das Skills de Segurança no `dio-agent-main`
Configurei no `AGENTS.md` e em `skills/incident-response/` as instruções, o fluxo de 7 etapas e a base de conhecimento (`incident-response-basics.md` e `security-basics.md`) para orientar investigações defensivas. O pacote completo de integração e laboratório está registrado em [`incident-response-skill-package/`](incident-response-skill-package/).

![README da skill incident-response](evidencias/dio-agent-skills/01-incident-response-readme.png)
*Figura 1: Definição de objetivo, fluxo de 7 etapas e referência ao NIST SP 800-61 Rev. 3 em `skills/incident-response/README.md`.*

![SKILL.md de incident-response](evidencias/dio-agent-skills/02-incident-response-skill.png)
*Figura 2: Etapas 5, 6 e 7 da skill `incident-response` (impacto/severidade, contenção/erradicação/recuperação e lições aprendidas).*

![Tabela de skills no AGENTS.md](evidencias/dio-agent-skills/03-agents-md-tabela-skills.png)
*Figura 3: Roteamento da skill de Resposta a Incidentes na tabela do `AGENTS.md`.*

![Seção Security Skills no AGENTS.md](evidencias/dio-agent-skills/04-agents-md-security-skills.png)
*Figura 4: Definição dos gatilhos para `vulnerability-analysis` e `incident-response` no `AGENTS.md`.*

---

### 2. Análise de Log Simulado com o Agente Hermes
Utilizei o ambiente no VS Code para testar a análise do arquivo `dio-agent-main/lab/evidencias/auth-simulado.log` (10 registros, fuso `-03:00`).

**Fatos observados na saída do agente:**
- 5 falhas de autenticação SSH vindas de `192.168.56.20` (para `suporte`, `admin` e `analyst`), seguidas de login bem-sucedido de `analyst` (`09:13:44`) e execução de `sudo /usr/bin/id` como `root` (`09:14:02–09:14:06`).
- Posteriormente, login por chave pública de `ops` a partir de `192.168.56.10`.
- Classificação preliminar de **severidade alta para investigação (confiança média)**, com recomendação de **não executar mudanças automaticamente** antes de preservar os registros e validar a política de `sudo`.

![Ambiente VS Code e terminal Hermes](evidencias/incident-response/01-vscode-dio-agent-e-hermes.png)
*Figura 5: Estrutura do `dio-agent-main` no VS Code e execução da análise defensiva no terminal.*

![Resumo e linha do tempo pelo Hermes](evidencias/incident-response/02-hermes-analise-auth-simulado.png)
*Figura 6: Resumo, linha do tempo e separação entre fatos e hipóteses sobre `auth-simulado.log`.*

![Impacto, evidências adicionais e resposta recomendada](evidencias/incident-response/03-hermes-impacto-e-resposta.png)
*Figura 7: Avaliação de impacto/severidade, evidências adicionais necessárias e plano de contenção, erradicação e recuperação.*

---

## 🛡️ Segurança e Mecanismos de Mitigação

As medidas defensivas detalhadas estão em [security-mitigations.md](documentation/security-mitigations.md), destacando o princípio do menor privilégio, restrição de acesso SSH por origem/chave pública, preservação de logs e resposta estruturada a incidentes.

---

## 📝 Considerações Finais

Este repositório consolida a etapa final da minha trilha de Cibersegurança, conectando a visão de exploração e análise de ameaças com a construção de processos estruturados de **defesa, triagem e resposta a incidentes**.
