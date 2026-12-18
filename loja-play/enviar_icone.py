#!/usr/bin/env python3
"""Evans Languages — envia o ícone da loja (loja-play/icone-512.png) para a página do app na Play Store.
Uso:  python3 loja-play/enviar_icone.py
Usa a conta de serviço play-publicar (chave em ~/.play-chave.json). Troca o ícone em todas as línguas da página.
Made by Evangelista PS
"""
import pathlib
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

PACOTE = "com.evangelistapsilva.evans"
CHAVE = pathlib.Path.home() / ".play-chave.json"
ICONE = pathlib.Path(__file__).resolve().parent / "icone-512.png"

cred = service_account.Credentials.from_service_account_file(str(CHAVE), scopes=["https://www.googleapis.com/auth/androidpublisher"])
play = build("androidpublisher", "v3", credentials=cred, cache_discovery=False)
ed = play.edits()
edit = ed.insert(packageName=PACOTE, body={}).execute()["id"]
linguas = [l["language"] for l in ed.listings().list(packageName=PACOTE, editId=edit).execute().get("listings", [])]
for lg in linguas:
    ed.images().deleteall(packageName=PACOTE, editId=edit, language=lg, imageType="icon").execute()
    ed.images().upload(packageName=PACOTE, editId=edit, language=lg, imageType="icon",
                       media_body=MediaFileUpload(str(ICONE), mimetype="image/png")).execute()
    print("ícone enviado:", lg)
try:
    ed.commit(packageName=PACOTE, editId=edit).execute()
except HttpError as erro:
    if "changesNotSentForReview" not in str(erro): raise
    ed.commit(packageName=PACOTE, editId=edit, changesNotSentForReview=True).execute()
    print("Aviso: a mudança ficou salva, mas precisa ser enviada para revisão no Play Console (Visão geral da publicação).")
print("✓ Ícone novo na página da Play Store.")
