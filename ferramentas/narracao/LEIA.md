# Narração + trilha dos reels

- Voz: Piper TTS offline (pt_BR-faber-medium), sem conta e sem custo:
  `pip install piper-tts --break-system-packages` e baixar `pt_BR-faber-medium.onnx` + `.json` de huggingface.co/rhasspy/piper-voices em `piper/`.
- `roteiros.json`: por vídeo, `b` = início de cada tela (em segundos, último = duração) e `t` = fala de cada tela (texto falado das telas já aprovadas; números por extenso).
- Trilha: original, gerada em numpy (sem direitos autorais de terceiros), 10% sob a voz; loudnorm -14 LUFS.
- Fala que não cabe na tela é acelerada até 1,45x; conferir a lista impressa (nada com "ESTOURA").
- Conferência: transcrever com faster-whisper (modelo small) e ler se as frases saem certas.
- O edge-tts NÃO funciona aqui (o proxy não aceita WebSocket).
