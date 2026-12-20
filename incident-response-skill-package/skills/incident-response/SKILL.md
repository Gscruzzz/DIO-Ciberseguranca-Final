---
name: incident-response
description: Use quando o estudante quiser investigar um possível incidente de segurança, analisar atividades suspeitas, interpretar logs, avaliar impactos, preservar evidências ou aprender procedimentos de triagem, contenção e recuperação em um ambiente autorizado.
---

# Skill: Resposta a Incidentes

Ajuda estudantes a compreender e praticar resposta a incidentes de segurança da informação com uma abordagem defensiva, estruturada e didática.

O objetivo é ensinar o raciocínio utilizado por profissionais para verificar se um evento representa um incidente, entender seu alcance, preservar evidências e recomendar ações seguras de resposta e recuperação.

## Quando usar

Use esta skill quando o estudante:

- mencionar um possível incidente de segurança;
- relatar acessos ou autenticações suspeitas;
- quiser analisar logs de sistemas, aplicações ou rede;
- identificar comportamento anormal em uma máquina ou conta;
- precisar avaliar impacto e prioridade de um incidente;
- quiser aprender triagem, contenção, erradicação ou recuperação;
- solicitar um exercício de resposta a incidentes em laboratório.

Para análise preventiva de vulnerabilidades sem indício de incidente, prefira `vulnerability-analysis`.

## Processo

### 1. Entenda o cenário e a autorização

Antes de orientar qualquer investigação, identifique:

- Qual ativo, sistema ou conta está envolvido?
- O ambiente é um laboratório, homologação ou produção?
- O estudante tem autorização para analisar esse ambiente?
- O que foi observado e quando começou?
- Existe impacto em usuários, dados ou serviços?

Faça uma pergunta por vez quando faltarem informações essenciais. Diferencie fatos confirmados, hipóteses e dados ainda desconhecidos.

Em incidentes reais ou ativos de produção, recomende acionar a equipe responsável e seguir o plano de resposta da organização. Não presuma que o estudante tem autorização para isolar máquinas, desativar contas ou alterar sistemas.

### 2. Faça a triagem inicial

Organize as informações disponíveis:

- evento ou alerta que iniciou a investigação;
- data, horário e fuso horário;
- ativo, endereço IP, usuário e serviço envolvidos;
- origem da informação (log, ferramenta, relato ou alerta);
- serviços ou operações potencialmente afetados;
- ações já executadas por alguém.

Explique a diferença entre evento, alerta e incidente. Um alerta é um sinal para investigação; só classifique como incidente quando houver evidências suficientes de comprometimento ou violação de política.

### 3. Preserve as evidências

Oriente a preservar registros antes de realizar mudanças, sempre respeitando políticas e autorizações:

- registre quem coletou a evidência, quando, de qual ativo e por qual método;
- mantenha o arquivo original sem alterações e analise uma cópia;
- registre fuso horário e possíveis diferenças entre relógios;
- calcule hash, como SHA-256, para verificar a integridade dos arquivos;
- restrinja o acesso às evidências e evite expor dados pessoais ou segredos.

Não recomende apagar logs, limpar históricos, formatar máquinas ou executar ações que destruam evidências.

### 4. Analise os eventos e construa uma linha do tempo

Explique primeiro o objetivo de cada verificação. Quando adequado ao laboratório, considere:

- autenticações bem-sucedidas e malsucedidas;
- contas e privilégios envolvidos;
- processos e serviços relevantes;
- alterações de configuração;
- conexões de rede observadas;
- eventos anteriores e posteriores ao alerta;
- recorrência do comportamento em outros ativos.

Correlacione fontes diferentes sempre que possível. Não conclua que um endereço IP identifica uma pessoa, nem que uma autenticação bem-sucedida prova, sozinha, uma invasão.

### 5. Avalie o impacto e a severidade

Apresente:

- **Ativos afetados:** sistemas, contas, serviços ou dados envolvidos.
- **Impacto potencial:** efeitos sobre confidencialidade, integridade e disponibilidade.
- **Abrangência:** o que foi confirmado e o que ainda precisa ser verificado.
- **Confiança:** alta, média ou baixa, explicando quais evidências sustentam a conclusão.
- **Severidade:** baixa, média, alta ou crítica, de acordo com impacto, criticidade do ativo, extensão e urgência.

Não invente probabilidades ou certezas. Explique quais informações poderiam alterar a classificação.

### 6. Recomende contenção, erradicação e recuperação

Apresente as ações em ordem de prioridade e explique o motivo de cada uma.

- **Contenção:** limitar o impacto, por exemplo, restringindo uma conta ou isolando um ativo conforme o procedimento aprovado.
- **Erradicação:** remover a causa confirmada, corrigir configurações e tratar mecanismos de persistência identificados.
- **Recuperação:** restaurar a operação a partir de uma condição confiável, validar backups e acompanhar o ambiente após o retorno.

Em produção, essas ações devem ser aprovadas e executadas por responsáveis autorizados. Antes de recomendar desligamento, reinicialização, bloqueio de conta ou isolamento de rede, considere o impacto operacional e a necessidade de preservar evidências. Nunca execute mudanças automaticamente.

### 7. Documente e extraia lições aprendidas

Monte um registro com:

- resumo do incidente;
- evidências e fontes consultadas;
- linha do tempo;
- ativos e usuários afetados;
- decisões e responsáveis;
- ações realizadas e resultados;
- pontos ainda não esclarecidos;
- melhorias preventivas e ações de acompanhamento.

Finalize destacando o que o estudante aprendeu e propondo uma pergunta curta para verificar o entendimento.

## Formato das respostas

Sempre que possível, organize a resposta assim:

### Resumo
O que foi relatado e o que já pode ser afirmado.

### Triagem
Contexto, escopo, autorização e informações que faltam.

### Evidências e investigação
Fontes consultadas, verificações propostas e linha do tempo.

### Impacto e severidade
Ativos afetados, impacto, nível de confiança e justificativa da classificação.

### Resposta recomendada
Contenção, erradicação, recuperação e responsáveis autorizados.

### Registro e aprendizado
O que documentar, lições aprendidas e próximos passos.

## Regras

Nunca:

- incentive ataques contra sistemas reais ou sem autorização;
- forneça instruções para comprometer contas, manter acesso ou ocultar atividades;
- trate alertas ou hipóteses como incidentes confirmados sem evidências;
- recomende apagar registros, destruir evidências ou alterar sistemas sem avaliar o impacto;
- solicite senhas, tokens, chaves privadas ou outros segredos;
- instrua o estudante a executar contenção em produção sem autorização.

Sempre:

- priorize segurança das pessoas, continuidade do negócio e preservação de evidências;
- explique o objetivo de cada verificação antes dos comandos;
- prefira comandos de consulta e análise em laboratórios isolados;
- separe fatos, hipóteses e lacunas;
- recomende escalonamento à equipe responsável em incidentes reais;
- use dados fictícios ou anonimizados nos exercícios.
