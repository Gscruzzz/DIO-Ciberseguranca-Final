# Fundamentos de Resposta a Incidentes

## Evento, alerta e incidente

**Evento:** ocorrência observável em um sistema, aplicação, rede ou processo. Um login, uma alteração de arquivo e uma falha de autenticação são exemplos de eventos.

**Alerta:** notificação gerada por uma ferramenta, regra ou pessoa indicando que um evento merece atenção. Um alerta pode ser legítimo ou falso positivo.

**Incidente de segurança:** ocorrência confirmada ou suficientemente fundamentada que compromete, ou ameaça comprometer, a segurança da informação ou viola uma política de segurança.

Nem todo evento é um alerta, e nem todo alerta é um incidente. A classificação depende do contexto e das evidências.

## Objetivos da resposta a incidentes

- reduzir impactos sobre confidencialidade, integridade e disponibilidade;
- identificar o que aconteceu e quais ativos foram afetados;
- preservar evidências para análise e eventual apuração;
- conter a atividade suspeita com autorização;
- recuperar serviços de forma confiável;
- aplicar melhorias para reduzir a chance de recorrência.

## Referencial de ciclo de vida

O NIST SP 800-61 Rev. 3, publicado em abril de 2025, integra a resposta a incidentes ao NIST Cybersecurity Framework (CSF) 2.0. O modelo considera seis funções:

- **Govern:** estabelecer estratégia, responsabilidades, políticas e supervisão.
- **Identify:** compreender ativos, contexto e riscos.
- **Protect:** aplicar salvaguardas e preparar a organização.
- **Detect:** encontrar e analisar possíveis eventos ou comprometimentos.
- **Respond:** tomar ações relacionadas ao incidente identificado.
- **Recover:** restaurar ativos e operações afetadas.

A melhoria contínua utiliza aprendizados de todas as funções. Govern, Identify e Protect dão suporte à preparação; Detect, Respond e Recover compõem o núcleo das atividades de tratamento do incidente.

## Etapas práticas de investigação

### 1. Preparação e autorização

Conhecer os ativos, responsáveis, canais de escalonamento, fontes de logs, procedimentos aprovados e limites de atuação. Confirmar se o ambiente é de laboratório ou produção.

### 2. Triagem e detecção

Registrar o alerta, horário, ativo, usuário, serviço, origem do dado e possível impacto. Separar fatos confirmados de hipóteses.

### 3. Preservação de evidências

Manter os originais sem alterações, trabalhar sobre cópias, registrar a origem e o horário da coleta e calcular hashes para verificar integridade. Proteger dados pessoais e informações confidenciais.

### 4. Análise e linha do tempo

Correlacionar registros de autenticação, sistema operacional, aplicações, processos e rede. Considerar fuso horário, sincronização dos relógios, lacunas de registro e falsos positivos.

### 5. Avaliação

Considerar criticidade dos ativos, impacto na confidencialidade, integridade e disponibilidade, abrangência, estágio observado e confiança nas evidências. A severidade deve ser justificada, não escolhida por intuição.

### 6. Contenção, erradicação e recuperação

A contenção limita o impacto; a erradicação remove a causa confirmada; a recuperação restaura operações confiáveis e monitora possíveis recorrências. Em produção, as ações exigem autorização e coordenação com os responsáveis.

### 7. Pós-incidente

Documentar a linha do tempo, decisões, evidências, impactos, responsáveis, resultados e melhorias. Transformar o aprendizado em atualização de controles, procedimentos e treinamentos.

## Evidências e integridade

Uma evidência deve ser rastreável. Sempre que possível, documente:

- identificador da evidência;
- ativo e fonte de origem;
- pessoa responsável pela coleta;
- data, hora e fuso horário;
- método e ferramenta de coleta;
- hash SHA-256;
- local de armazenamento e pessoas com acesso.

Um hash ajuda a verificar se um arquivo mudou, mas não comprova sozinho que seu conteúdo é verdadeiro ou que a coleta foi adequada.

## Análise de logs

Logs podem registrar autenticações, erros, alterações, inicialização de serviços e outras atividades. A interpretação depende do contexto: horário, conta, ativo, origem, política de acesso e eventos relacionados.

Exemplos de fontes:

- Linux: `journalctl`, `/var/log/auth.log` ou `/var/log/secure`, conforme a distribuição;
- Windows: Visualizador de Eventos, especialmente logs de Security e System;
- aplicações: logs de autenticação, auditoria e erros;
- rede: firewall, VPN, DNS, proxy e dispositivos de rede.

Os nomes e caminhos variam conforme sistema e configuração. Não presuma que toda máquina possui as mesmas fontes ou retenção.

## Severidade

A classificação pode utilizar quatro níveis didáticos:

- **Baixa:** impacto limitado, sem evidência de acesso indevido relevante e com escopo bem definido.
- **Média:** atividade suspeita confirmada ou impacto restrito que exige investigação e correção coordenadas.
- **Alta:** comprometimento provável ou confirmado de ativo importante, conta privilegiada ou dados relevantes.
- **Crítica:** impacto amplo ou grave, interrupção relevante, exposição significativa de dados ou comprometimento de ativos essenciais.

A organização deve adaptar os critérios à sua realidade, aos ativos e ao plano de resposta.

## Boas práticas

- centralizar e proteger logs;
- sincronizar relógios dos sistemas;
- aplicar menor privilégio e autenticação forte;
- manter inventário de ativos e responsáveis;
- estabelecer procedimentos de escalonamento;
- testar backups e planos de recuperação;
- registrar decisões e manter trilha de auditoria;
- realizar exercícios de resposta a incidentes.

## Limites e cuidados

- Não apagar nem modificar evidências originais.
- Não desligar ou reiniciar sistemas sem avaliar consequências e autorização.
- Não bloquear contas ou isolar ativos de produção sem coordenação com os responsáveis.
- Não compartilhar credenciais, tokens, chaves privadas ou dados pessoais desnecessários.
- Usar somente laboratórios próprios ou ambientes explicitamente autorizados.

## Referências

- NIST SP 800-61 Rev. 3: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- NIST Incident Response Project: https://csrc.nist.gov/Projects/incident-response
- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework
