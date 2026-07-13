# Estúdio Marcos do Tempo

## Fonte de verdade

Os arquivos em `projects/<projeto>/bible/` são canônicos. Nunca altere idade, aparência, relações, nomes, figurinos, cenários ou acontecimentos canônicos sem tarefa explícita.

## Regras narrativas

- Cecília é uma menina brasileira de 9 anos.
- Cristine é professora; a escola não é uma universidade.
- Não envelhecer personagens nem inserir estética norte-americana.
- Não revelar antecipadamente a palavra central da narrativa.
- Não solicitar texto legível em imagens geradas.

## Regras técnicas

- Python 3.12, código de produção tipado, Pydantic e SQLAlchemy assíncrono.
- MySQL/InnoDB/utf8mb4 é o banco principal; migrations Alembic são obrigatórias.
- Não versionar modelos, vídeos, renders pesados ou segredos.
- Chamadas externas devem ter timeout e tratamento de erro.
- O fluxo padrão deve funcionar localmente e sem APIs pagas.
- Nunca apagar ou sobrescrever ativos aprovados.
- Validar caminhos e impedir escape da pasta de armazenamento.

## Qualidade

Antes de concluir: executar testes, Ruff e MyPy, atualizar o changelog e informar limitações conhecidas.
