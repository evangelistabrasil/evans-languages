#!/usr/bin/env bash
# Evans Languages — instala o Google Cloud CLI (gcloud) no Parrot/Debian e faz o login.
# Uso (uma vez só): bash ferramentas/vozes/instalar_gcloud.sh
# Made by Evangelista PS
set -euo pipefail
if ! command -v gcloud >/dev/null; then
  sudo apt-get update
  sudo apt-get install -y apt-transport-https ca-certificates gnupg curl
  curl -fsSL https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo gpg --dearmor --yes -o /usr/share/keyrings/cloud.google.gpg
  echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" | sudo tee /etc/apt/sources.list.d/google-cloud-sdk.list >/dev/null
  sudo apt-get update
  sudo apt-get install -y google-cloud-cli
fi
echo "Agora o navegador abre para você entrar com a conta Google do projeto (evangelistaps@gmail.com)."
gcloud auth login
gcloud config set project curso-de-frances-evans
echo "✓ gcloud pronto."
