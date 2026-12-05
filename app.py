# ==========================================================
# Classificador de mensagens por PALAVRAS-CHAVE (Streamlit + NLTK)
# Para rodar:  streamlit run app.py
# ==========================================================

# --- 1) IMPORTS --------------------------------------------
# streamlit = cria a página web; nltk = biblioteca de NLP.
# Aqui usamos o NLTK para TOKENIZAR: quebrar o texto em palavras.
import streamlit as st
import nltk

# --- 2) DOWNLOAD DOS MODELOS DE TOKENIZAÇÃO ----------------
# O tokenizador do NLTK (punkt) precisa de dados auxiliares.
# O download é feito só na primeira vez (depois fica em cache).
# 'punkt_tab' é o formato usado nas versões mais novas do NLTK.
nltk.download('punkt')
nltk.download('punkt_tab')

# --- 3) PALAVRAS-CHAVE POR ÁREA ----------------------------
# Esta é a "segmentação por área": cada área tem uma lista de
# palavras (ou expressões) que costumam aparecer nesse tipo de mensagem.
# Quer melhorar o app? Basta adicionar mais palavras aqui!
areas = {
    "suporte técnico": ["erro", "erros", "bug", "travou", "travando",
                        "não funciona", "nao funciona", "senha", "login",
                        "acesso", "app", "aplicativo", "sistema", "lento",
                        "instalar", "falha"],
    "financeiro":      ["fatura", "boleto", "boletos", "cobrança", "cobranca",
                        "cobrado", "pagamento", "pagar", "cartão", "cartao",
                        "nota fiscal", "preço", "preco", "valor", "parcela",
                        "parcelas", "mensalidade"],
    "reembolso":       ["reembolso", "estorno", "devolução", "devolucao",
                        "devolver", "cancelar", "cancelamento",
                        "dinheiro de volta", "ressarcimento"],
}

# --- 4) INTERFACE ------------------------------------------
st.title("📬 Classificador de Mensagens")
st.write("Digite uma mensagem por linha. O app agrupa cada uma por área.")

# st.text_area cria a caixa de texto grande onde o usuário digita.
texto = st.text_area("Mensagens (uma por linha):", height=200)

# st.button devolve True só no momento em que é clicado.
if st.button("Analisar"):

    # --- 5) SEPARAR AS MENSAGENS ---------------------------
    # Separa o texto em linhas e ignora linhas vazias.
    mensagens = [linha.strip() for linha in texto.split("\n") if linha.strip()]

    # Dicionário que vai guardar as mensagens agrupadas por área.
    grupos = {"suporte técnico": [], "financeiro": [], "reembolso": [], "geral": []}

    # --- 6) CLASSIFICAÇÃO POR PALAVRAS-CHAVE ---------------
    for msg in mensagens:

        # TOKENIZAÇÃO: quebra a mensagem em palavras (tokens).
        # Ex.: "O app travou!" -> ["o", "app", "travou", "!"]
        tokens = nltk.word_tokenize(msg.lower(), language="portuguese")

        # Junta os tokens de volta com espaços e coloca um espaço em cada
        # ponta. Assim, procurar " lento " encontra só a palavra inteira
        # (e NÃO acha "lento" dentro de "talento"). Expressões com mais de
        # uma palavra, como "nota fiscal", também continuam funcionando.
        texto_tokens = " " + " ".join(tokens) + " "

        # Para cada área, descobre quais palavras-chave apareceram.
        melhor_area = "geral"   # se nada bater, fica em "geral"
        melhor_score = 0        # SCORE = quantidade de palavras-chave encontradas
        melhores_palavras = []
        for area, palavras in areas.items():
            encontradas = [p for p in palavras if " " + p + " " in texto_tokens]
            if len(encontradas) > melhor_score:
                melhor_score = len(encontradas)
                melhor_area = area
                melhores_palavras = encontradas

        # Guarda a mensagem, o score e as palavras que justificam a área.
        grupos[melhor_area].append((msg, melhor_score, melhores_palavras))

    # --- 7) EXIBIÇÃO DOS RESULTADOS ------------------------
    # Mostra cada área como um bloco, com label, score e palavras-chave.
    for area, itens in grupos.items():
        st.subheader(f"{area.upper()} ({len(itens)})")
        if not itens:
            st.write("Nenhuma mensagem nesta área.")
        for msg, score, palavras in itens:
            st.write(f"**Label:** {area} | **Score:** {score} | "
                     f"**Palavras:** {', '.join(palavras) or '-'} → {msg}")
