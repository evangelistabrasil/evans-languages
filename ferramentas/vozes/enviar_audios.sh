#!/usr/bin/env bash
# Evans Languages — envia os áudios de ~/evans-audio para o Cloud Storage do Firebase (pasta audio/).
# Envia só o que é novo ou mudou; pode rodar quantas vezes quiser.
# Antes, uma vez só: bash ferramentas/vozes/instalar_gcloud.sh
# Uso: bash ferramentas/vozes/enviar_audios.sh
# Made by Evangelista PS
set -euo pipefail
BUCKET="gs://curso-de-frances-evans.firebasestorage.app"
ORIGEM="$HOME/evans-audio"
command -v gcloud >/dev/null || { echo "Falta o gcloud. Rode antes: bash ferramentas/vozes/instalar_gcloud.sh"; exit 1; }
[ -d "$ORIGEM" ] || { echo "Não achei $ORIGEM. Gere os áudios antes (gerar_audios.py)."; exit 1; }
echo "Enviando os áudios de $ORIGEM para $BUCKET/audio ..."
# só as pastas dos cursos (fr, en, es, de, pt) com os .mp3; os arquivos de controle (.json, .html) ficam no notebook
gcloud storage rsync "$ORIGEM" "$BUCKET/audio" --recursive \
  --exclude='^[^/]+$|\.tmp$|\.json$|\.html$' \
  --cache-control='public, max-age=31536000, immutable' \
  --content-type='audio/mpeg' \
  --project=curso-de-frances-evans
echo "✓ Áudios enviados."
