# Arquitetura

A aplicação é um monólito local FastAPI, com HTML/HTMX previsto para a interface. O domínio persiste em MySQL por SQLAlchemy assíncrono. Rotas de trabalho pesado apenas enfileiram `Job`; um worker local reivindica cada item com `SELECT ... FOR UPDATE SKIP LOCKED`.

Mídia fica fora do banco. O banco guarda caminhos internos, hashes e versões. `MediaStorageService` restringe arquivos à raiz configurada, gera nomes internos e promove arquivos por operação atômica.

ComfyUI, FFmpeg e Whisper estão deliberadamente fora desta entrega.
