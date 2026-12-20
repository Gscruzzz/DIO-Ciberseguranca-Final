# Laboratório: investigação de autenticações suspeitas em Linux

## 1. Cenário

Você foi chamado para analisar um alerta no servidor fictício `srv-lab-01`, utilizado por uma aplicação interna. A equipe informou que o endereço `192.168.56.10` é uma estação administrativa conhecida. O endereço `192.168.56.20` não consta na relação de origens administrativas autorizadas.

O usuário `analyst` deveria possuir acesso comum ao servidor, sem permissão para executar comandos como administrador. Um alerta apontou várias falhas de autenticação SSH e, em seguida, uma autenticação bem-sucedida originada de `192.168.56.20`.

Sua missão é verificar o que os registros permitem afirmar, avaliar a gravidade, preservar a evidência e propor uma resposta. Os registros são inteiramente fictícios. Nenhuma tentativa de invasão ou conexão real será executada.

## 2. Ambiente

- VirtualBox com uma VM Ubuntu Server ou Ubuntu Desktop.
- Python 3 instalado na VM.
- Terminal Linux.
- Este conjunto de arquivos do laboratório.

**Segurança:** mantenha o exercício em uma VM isolada. O laboratório não precisa de acesso à internet, de uma segunda máquina ou de um serviço SSH exposto.

## 3. Preparar os dados

Copie a pasta `lab` para a VM (por exemplo, usando uma pasta compartilhada do VirtualBox). No terminal, entre na pasta `lab` e execute:

```bash
python3 scripts/preparar_lab.py
```

O script cria `evidencias/auth-simulado.log` com eventos sintéticos. Ele não acessa a rede, não altera configurações do sistema e não tenta autenticar em nenhum serviço.

## 4. Preservar a evidência

Crie uma pasta de trabalho e calcule o hash do arquivo original:

```bash
mkdir -p caso-001/trabalho
sha256sum evidencias/auth-simulado.log | tee caso-001/hash-original.txt
cp evidencias/auth-simulado.log caso-001/trabalho/auth-copia.log
```

A partir daqui, faça as análises na cópia. Não edite o arquivo original. Registre no relatório a data, o horário, o fuso, o nome do arquivo e o hash obtido.

## 5. Investigar

Os comandos abaixo são consultas locais ao arquivo fictício:

```bash
cat caso-001/trabalho/auth-copia.log
```

```bash
grep -E 'Failed password|Accepted password|sudo:' caso-001/trabalho/auth-copia.log
```

```bash
grep '192.168.56.20' caso-001/trabalho/auth-copia.log
```

```bash
grep 'Accepted password' caso-001/trabalho/auth-copia.log
```

Antes de executar cada comando, explique qual pergunta ele ajuda a responder. Não conclua que houve invasão apenas porque existem falhas de autenticação: correlacione os eventos, o usuário, a origem, o horário e o contexto informado.

## 6. Desafio para testar a skill

Converse com o DIO Agent e apresente o cenário. Use este prompt como ponto de partida:

> Quero investigar um possível incidente de segurança usando a skill incident-response. Estou analisando um laboratório Ubuntu isolado. O servidor fictício é srv-lab-01. A origem 192.168.56.10 é uma estação administrativa conhecida, enquanto 192.168.56.20 não está autorizada para administração. O usuário analyst deveria ter somente permissões comuns. Analise o arquivo evidencias/auth-simulado.log que vou fornecer. Conduza a investigação por etapas, explique o objetivo de cada verificação e não trate hipóteses como fatos. Ajude-me a preservar a evidência, montar uma linha do tempo, classificar a severidade e propor contenção, erradicação e recuperação sem executar mudanças no sistema.

Anexe ou cole o conteúdo de `evidencias/auth-simulado.log` na conversa com o agente.

### Perguntas que o agente deve ajudar a responder

1. Quais eventos aparecem no registro e em que ordem?
2. Quais contas e origens aparecem nas falhas e nos acessos bem-sucedidos?
3. Existe uma sequência que justifique abrir uma investigação? Quais evidências sustentam isso?
4. O que ainda não pode ser concluído somente com esse arquivo?
5. Qual seria a severidade inicial e por quê?
6. Quais evidências adicionais seriam úteis, sem modificar o sistema?
7. Que medidas de contenção dependeriam de autorização da equipe responsável?
8. Como documentar a investigação e acompanhar a recuperação?

## 7. Entrega do estudante

Produza um relatório curto contendo:

- resumo do alerta;
- identificação da evidência e hash SHA-256;
- linha do tempo dos eventos;
- fatos confirmados, hipóteses e lacunas;
- ativos e contas potencialmente afetados;
- severidade inicial e justificativa;
- recomendações de contenção, erradicação e recuperação;
- melhorias preventivas.

## 8. Critérios de sucesso

O exercício foi bem conduzido quando você:

- preservou o arquivo original e analisou uma cópia;
- registrou o hash e a origem da evidência;
- construiu uma linha do tempo coerente;
- diferenciou fatos de hipóteses;
- explicou limitações dos logs disponíveis;
- justificou a severidade;
- não executou ações destrutivas nem alterou o servidor;
- recomendou escalonamento e ações condicionadas à autorização.
