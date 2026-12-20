# Resposta a Incidentes e Análise de Logs (`incident-response`)

Documentação do módulo de **Resposta a Incidentes** estruturado no projeto `dio-agent-main` com base no **NIST SP 800-61 Rev. 3** (alinhado ao NIST Cybersecurity Framework 2.0).

## Propósito da Pasta `incident-response-skill-package/`
A pasta [`incident-response-skill-package/`](../incident-response-skill-package/) registra a **skill customizada criada por mim** para estender o agente da DIO com capacidades de investigação defensiva e resposta a incidentes. Nela estão documentados:
- A definição da skill (`skills/incident-response/SKILL.md` e `README.md`);
- A base de conhecimento (`agent/knowledge/incident-response-basics.md`);
- Os arquivos de integração com o agente (`integracao/AGENTS.md-adicao.md` e `README-principal-adicao.md`);
- O laboratório prático com log simulado (`lab/evidencias/auth-simulado.log` e `lab/scripts/preparar_lab.py`).

## Fluxo Aplicado
1. **Entendimento e autorização:** Confirmar o escopo antes de qualquer ação.
2. **Triagem inicial:** Diferenciar eventos, alertas e incidentes.
3. **Preservação de evidências:** Trabalhar sobre cópia/arquivo local sem alterar o sistema.
4. **Análise e linha do tempo:** Correlacionar registros (ex.: `auth-simulado.log` analisado pelo agente Hermes).
5. **Impacto e severidade:** Classificar confiança e severidade com base apenas nos fatos observados.
6. **Contenção, erradicação e recuperação:** Recomendar ações proporcionais sem execução automática em produção.
7. **Documentação e lições aprendidas:** Registrar decisões, pontos em aberto e melhorias preventivas.
