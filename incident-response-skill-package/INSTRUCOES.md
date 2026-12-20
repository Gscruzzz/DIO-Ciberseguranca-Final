# Pacote da skill incident-response

Este pacote contém os arquivos da nova skill e um laboratório defensivo para testá-la.

## Estrutura

```text
skills/
└── incident-response/
    ├── SKILL.md
    └── README.md
agent/
└── knowledge/
    └── incident-response-basics.md
integracao/
├── AGENTS.md-adicao.md
└── README-principal-adicao.md
lab/
├── README.md
├── evidencias/
│   └── auth-simulado.log
└── scripts/
    └── preparar_lab.py
```

## Como aplicar no seu DIO Agent

1. Copie `skills/incident-response/` para a pasta `skills/` do seu repositório.
2. Copie `agent/knowledge/incident-response-basics.md` para `agent/knowledge/`.
3. Abra `integracao/AGENTS.md-adicao.md` e acrescente os trechos indicados ao seu `AGENTS.md`, sem substituir o conteúdo existente.
4. Abra `integracao/README-principal-adicao.md` e acrescente a linha indicada à tabela de skills do `README.md` principal.
5. Siga `lab/README.md` para executar o exercício de laboratório.

O pacote não contém cópias completas de `AGENTS.md` ou do `README.md` principal, pois esses arquivos já podem ter personalizações suas. Os documentos em `integracao/` são trechos de inserção.
