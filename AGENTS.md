# AGENTS.md

## O que é o projeto

Pacote Python sintético, sem dados reais e sem dependências de execução. Serve para exercitar a fábrica.

## Como testar

`./verificar.sh` (lint, formatação e testes). O CI roda o mesmo comando. Precisa de Python 3.14 e `ruff` 0.17.8.

## Regras

- Mudar só o que a issue pede.
- Toda mudança de comportamento vem com teste em `testes/`.
- Trabalhar em branch e abrir PR; nunca fazer push na `main`.
- Usar só a biblioteca padrão.

## Aprendido

Uma linha por regra, com o registro que a originou.

- Nos testes, grave arquivos só dentro de diretório criado com tempfile; se o código usa um caminho fixo fora do projeto (como /tmp/x), deixe-o numa constante e substitua-a no teste com unittest.mock.patch, mantendo o valor que a issue pede. (fabrica-laboratorio-13-20261224T212743Z)
