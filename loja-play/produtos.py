#!/usr/bin/env python3
"""Evans Languages — cria e atualiza os produtos do Google Play pelo terminal.

Usa a mesma conta de serviço do envio das versões (~/.play-chave.json).
Na Play Console, a conta de serviço precisa da permissão
"Gerenciar pedidos e assinaturas" / "Gerenciar produtos no app" (Usuários e permissões).

    pip install --user google-api-python-client google-auth
    python3 loja-play/produtos.py --mostrar          # só mostra o que vai criar (não muda nada)
    python3 loja-play/produtos.py --criar            # cria/atualiza os produtos novos (Família, upgrade, convênio)
    python3 loja-play/produtos.py --precos-novos     # A PARTIR DE 01/02/2027: individuais a R$ 79,90 e R$ 249,90

Os preços são em reais (Brasil). Para os outros países, o Google converte para a moeda local.
Made by Evangelista PS
"""
import argparse, json, os, sys
from decimal import Decimal

PACOTE = "com.evangelistapsilva.evans"
CHAVE = os.path.expanduser(os.environ.get("PLAY_CHAVE", "~/.play-chave.json"))

# --- produtos novos -----------------------------------------------------------
# (os mesmos IDs ficam em functions/index.js e www/conta.js)
UNICOS = [   # produtos únicos (one-time)
    {"id": "evans_familia_vitalicio", "preco": "449.90",
     "pt": ("Família vitalício: você + 4 pessoas", "Níveis B1 a C2 de todos os idiomas, para sempre, para você e até 4 pessoas da família. Pagamento único."),
     "es": ("Familia vitalicio: tú + 4 personas", "Niveles B1 a C2 de todos los idiomas, para siempre, para ti y hasta 4 familiares. Pago único."),
     "en": ("Family lifetime: you + 4 people", "Levels B1 to C2 of every language, forever, for you and up to 4 family members. One payment.")},
    {"id": "evans_upgrade_familia_vitalicio", "preco": "200.00",
     "pt": ("Upgrade para Família vitalício", "Para quem já tem o vitalício individual: libera o Premium para até 4 pessoas da família. Pagamento único."),
     "es": ("Pasar a Familia vitalicio", "Para quien ya tiene el vitalicio individual: da el Premium a hasta 4 familiares. Pago único."),
     "en": ("Upgrade to Family lifetime", "For lifetime plan owners: gives Premium to up to 4 family members. One payment.")},
    {"id": "evans_upgrade_familia_anual", "preco": "70.00",
     "pt": ("Upgrade para Família (anual)", "Para quem tem o plano anual: libera o Premium para até 4 pessoas até o fim do seu plano anual."),
     "es": ("Pasar a Familia (anual)", "Para quien tiene el plan anual: da el Premium a hasta 4 familiares hasta el fin de su plan anual."),
     "en": ("Upgrade to Family (yearly)", "For yearly plan owners: gives Premium to up to 4 family members until your yearly plan ends.")},
    {"id": "evans_convenio_vitalicio", "preco": "174.90",
     "pt": ("Vitalício — convênio (30% off)", "Níveis B1 a C2 de todos os idiomas, para sempre, com o desconto do convênio da sua instituição."),
     "es": ("Vitalicio — convenio (30% dto.)", "Niveles B1 a C2 de todos los idiomas, para siempre, con el descuento del convenio de tu institución."),
     "en": ("Lifetime — partner (30% off)", "Levels B1 to C2 of every language, forever, with your institution's partner discount.")},
]
ASSINATURAS = [   # assinaturas PRÉ-PAGAS de 1 ano (não renovam sozinhas)
    {"id": "evans_familia_anual", "base": "familia-anual-prepago", "preco": "149.90",
     "pt": ("Família anual: você + 4 pessoas", "Níveis B1 a C2 de todos os idiomas por 1 ano, para você e até 4 pessoas. Não renova sozinho."),
     "es": ("Familia anual: tú + 4 personas", "Niveles B1 a C2 de todos los idiomas durante 1 año, para ti y hasta 4 personas. No se renueva solo."),
     "en": ("Family yearly: you + 4 people", "Levels B1 to C2 of every language for 1 year, for you and up to 4 people. No automatic renewal.")},
    {"id": "evans_convenio_anual", "base": "convenio-anual-prepago", "preco": "55.90",
     "pt": ("Anual — convênio (30% off)", "Níveis B1 a C2 de todos os idiomas por 1 ano, com o desconto do convênio. Não renova sozinho."),
     "es": ("Anual — convenio (30% dto.)", "Niveles B1 a C2 de todos los idiomas durante 1 año, con el descuento del convenio. No se renueva solo."),
     "en": ("Yearly — partner (30% off)", "Levels B1 to C2 of every language for 1 year, with the partner discount. No automatic renewal.")},
]
# produtos que já existem: preço novo só depois do preço de lançamento (01/02/2027)
INDIVIDUAIS_NOVOS = {"evangelista_premium_b1_c2": "249.90", ("evans_premium_anual", "anual-prepago"): "79.90"}
LINGUAS = {"pt": "pt-BR", "es": "es-ES", "en": "en-US"}


def dinheiro(valor, moeda="BRL"):
    d = Decimal(valor)
    return {"currencyCode": moeda, "units": str(int(d)), "nanos": int((d - int(d)) * 10**9)}


def api():
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    if not os.path.exists(CHAVE):
        sys.exit(f"Não achei a chave da conta de serviço em {CHAVE}.")
    cred = service_account.Credentials.from_service_account_file(CHAVE, scopes=["https://www.googleapis.com/auth/androidpublisher"])
    return build("androidpublisher", "v3", credentials=cred, cache_discovery=False)


def converter(svc, preco):
    """Pede ao Google o preço de cada país a partir do preço em reais."""
    r = svc.monetization().convertRegionPrices(packageName=PACOTE, body={"price": dinheiro(preco)}).execute()
    regioes = {cod: v["price"] for cod, v in r.get("convertedRegionPrices", {}).items()}
    regioes["BR"] = dinheiro(preco)                  # no Brasil, o preço exato da tabela
    outros = r.get("convertedOtherRegionsPrice", {})
    return regioes, outros, r.get("regionVersion", {}).get("version")


def criar_unico(svc, p):
    regioes, outros, versao = converter(svc, p["preco"])
    corpo = {
        "packageName": PACOTE, "productId": p["id"],
        "listings": [{"languageCode": LINGUAS[l], "title": p[l][0][:55], "description": p[l][1][:200]} for l in LINGUAS],
        "purchaseOptions": [{
            "purchaseOptionId": "compra",
            "buyOption": {"legacyCompatible": True},
            "regionalPricingAndAvailabilityConfigs": [{"regionCode": c, "price": v, "availability": "AVAILABLE"} for c, v in sorted(regioes.items())],
            "newRegionsConfig": {"usdPrice": outros.get("usdPrice"), "eurPrice": outros.get("eurPrice"), "availability": "AVAILABLE"},
        }],
    }
    svc.monetization().onetimeproducts().patch(packageName=PACOTE, productId=p["id"], allowMissing=True,
        regionsVersion_version=versao, updateMask="listings,purchaseOptions", body=corpo).execute()
    svc.monetization().onetimeproducts().purchaseOptions().batchUpdateStates(packageName=PACOTE, productId=p["id"], body={"requests": [
        {"activatePurchaseOptionRequest": {"packageName": PACOTE, "productId": p["id"], "purchaseOptionId": "compra"}}]}).execute()
    print(f"  ✔ {p['id']}  R$ {p['preco']}  (ativo)")


def criar_assinatura(svc, p):
    regioes, outros, versao = converter(svc, p["preco"])
    base = {
        "basePlanId": p["base"],
        "prepaidBasePlanType": {"billingPeriodDuration": "P1Y", "timeExtension": "TIME_EXTENSION_ACTIVE"},
        "regionalConfigs": [{"regionCode": c, "price": v, "newSubscriberAvailability": True} for c, v in sorted(regioes.items())],
        "otherRegionsConfig": {"usdPrice": outros.get("usdPrice"), "eurPrice": outros.get("eurPrice"), "newSubscriberAvailability": True},
    }
    corpo = {
        "packageName": PACOTE, "productId": p["id"],
        "listings": [{"languageCode": LINGUAS[l], "title": p[l][0], "description": p[l][1][:200]} for l in LINGUAS],
        "basePlans": [base],
        "taxAndComplianceSettings": {"eeaWithdrawalRightType": "WITHDRAWAL_RIGHT_DIGITAL_CONTENT"},
    }
    subs = svc.monetization().subscriptions()
    try:
        subs.get(packageName=PACOTE, productId=p["id"]).execute()
        subs.patch(packageName=PACOTE, productId=p["id"], regionsVersion_version=versao, updateMask="listings,basePlans", body=corpo).execute()
    except Exception as e:
        if "404" not in str(e) and "not found" not in str(e).lower():
            raise
        subs.create(packageName=PACOTE, productId=p["id"], regionsVersion_version=versao, body=corpo).execute()
    try:
        subs.basePlans().activate(packageName=PACOTE, productId=p["id"], basePlanId=p["base"], body={}).execute()
    except Exception as e:
        if "already" not in str(e).lower():
            raise
    print(f"  ✔ {p['id']} / {p['base']}  R$ {p['preco']} por 1 ano, pré-pago (ativo)")


def precos_novos(svc):
    """Troca o preço dos planos individuais. Quem já comprou continua com o que comprou."""
    for chave, preco in INDIVIDUAIS_NOVOS.items():
        regioes, outros, versao = converter(svc, preco)
        if isinstance(chave, tuple):
            pid, base_id = chave
            sub = svc.monetization().subscriptions().get(packageName=PACOTE, productId=pid).execute()
            for b in sub.get("basePlans", []):
                if b["basePlanId"] == base_id:
                    b["regionalConfigs"] = [{"regionCode": c, "price": v, "newSubscriberAvailability": True} for c, v in sorted(regioes.items())]
                    b["otherRegionsConfig"] = {"usdPrice": outros.get("usdPrice"), "eurPrice": outros.get("eurPrice"), "newSubscriberAvailability": True}
                b.pop("state", None)
            sub.pop("archived", None)
            svc.monetization().subscriptions().patch(packageName=PACOTE, productId=pid, regionsVersion_version=versao, updateMask="basePlans", body=sub).execute()
            print(f"  ✔ {pid} / {base_id}  agora R$ {preco}")
        else:
            prod = svc.monetization().onetimeproducts().get(packageName=PACOTE, productId=chave).execute()
            prod.pop("regionsVersion", None)
            for o in prod.get("purchaseOptions", []):
                if "buyOption" in o:
                    o["regionalPricingAndAvailabilityConfigs"] = [{"regionCode": c, "price": v, "availability": "AVAILABLE"} for c, v in sorted(regioes.items())]
                    o["newRegionsConfig"] = {"usdPrice": outros.get("usdPrice"), "eurPrice": outros.get("eurPrice"), "availability": "AVAILABLE"}
                    o.pop("state", None)
            svc.monetization().onetimeproducts().patch(packageName=PACOTE, productId=chave, regionsVersion_version=versao,
                updateMask="purchaseOptions", body=prod).execute()
            print(f"  ✔ {chave}  agora R$ {preco}")


def main():
    ap = argparse.ArgumentParser(description="Produtos do Evans Languages no Google Play")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--mostrar", action="store_true", help="só mostra a lista, sem mudar nada")
    g.add_argument("--criar", action="store_true", help="cria/atualiza Família, upgrade e convênio")
    g.add_argument("--precos-novos", action="store_true", help="a partir de 01/02/2027: individuais a R$ 79,90 e R$ 249,90")
    a = ap.parse_args()
    if a.mostrar:
        print("Produtos únicos:")
        for p in UNICOS: print(f"  {p['id']:34} R$ {p['preco']:>7}   {p['pt'][0]}")
        print("Assinaturas pré-pagas de 1 ano:")
        for p in ASSINATURAS: print(f"  {p['id']:34} R$ {p['preco']:>7}   {p['pt'][0]}  (plano {p['base']})")
        print("Depois de 31/01/2027 (--precos-novos):")
        for k, v in INDIVIDUAIS_NOVOS.items(): print(f"  {k if isinstance(k, str) else ' / '.join(k):34} R$ {v:>7}")
        return
    svc = api()
    if a.criar:
        print("Criando produtos no Google Play…")
        for p in UNICOS: criar_unico(svc, p)
        for p in ASSINATURAS: criar_assinatura(svc, p)
        print("Pronto. Confira em Play Console → Monetizar com o Google Play → Produtos.")
    else:
        print("Atualizando os preços dos planos individuais…")
        precos_novos(svc)
        print("Pronto. Lembre de conferir a página planos.html (ela já troca os preços sozinha a partir de 01/02/2027).")


if __name__ == "__main__":
    main()
