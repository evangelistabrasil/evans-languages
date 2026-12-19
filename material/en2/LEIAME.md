# Inglês v2 — fontes das lições

Cada arquivo `uNNN*.py` traz as lições de uma unidade (lista `L`).
Para gerar o que o app usa (`www/en2/indice.js` e `www/en2/uNNN.js`):

    python3 material/en2/build.py

O curso novo é o curso padrão de inglês no site e no app (`?en2=0` volta ao curso antigo; `?en2=1` volta ao novo).
Na primeira vez, quem já estudava no curso antigo leva o progresso do A2 em diante e mantém os níveis que já tinha liberado.
Plano: A1 1–200 · A2 201–400 · B1 401–800 · B2 801–1200 · C1 1201–1600 · C2 1601–2400 · trilha TOEFL & IELTS 2401–2500 (unidades 241–250, liberada depois do B1)
(unidades de 10 lições: 8 de conteúdo, 1 de leitura e escrita, 1 de revisão).

`uNNNx.py` traz o conteúdo extra de cada lição da unidade: a 2ª cena do diálogo (`cena2`),
mais lacunas (`ex2`, vão para a aba Praticar), frases para a fala (`falar`) e os exercícios
de reescrever frases (`trans`, aba Praticar).
