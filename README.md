[README.md](https://github.com/user-attachments/files/35895359/README.md)
# CLASSIFICADOR-DE-MENSAGENS---NLTK
📬 Beginner-friendly NLP app that classifies messages into technical support, billing, refund, or general using Streamlit and NLTK.
# 📬 Classificador de Mensagens (Streamlit + NLTK)

Aplicação simples para iniciantes em NLP. Ela recebe várias mensagens, classifica cada uma em uma área e mostra o resultado agrupado, com o label e o score de sentimento.

## Áreas de classificação

| Área | Exemplos de mensagens |
|---|---|
| **suporte técnico** | "O app travou", "Esqueci minha senha" |
| **financeiro** | "Meu boleto veio errado", "Cobrança duplicada" |
| **reembolso** | "Quero o estorno da compra", "Preciso devolver o produto" |
| **geral** | "Vocês atendem aos sábados?", "Obrigado pela ajuda" |

## Como funciona

1. Você digita uma mensagem por linha no campo de texto.
2. O texto é convertido para minúsculas.
3. O app conta quantas palavras-chave de cada área aparecem na mensagem.
4. A área com mais acertos vence. Se nenhuma palavra bater, a mensagem vai para **geral**.
5. O **VADER** (NLTK) calcula um score de sentimento (`compound`), de -1 a +1.
6. As mensagens são exibidas agrupadas por área.

## Instalação e execução

Requisito: Python 3.9 ou superior.

```bash
# 1. (Opcional) crie um ambiente virtual
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Rode o app
streamlit run app.py
```

O navegador abrirá em `http://localhost:8501`. Na primeira execução, o app baixa o `vader_lexicon` do NLTK automaticamente (é necessário internet nessa etapa).

## Estrutura do projeto

```
.
├── app.py              # Aplicação completa (interface + classificação)
├── requirements.txt    # Dependências: streamlit e nltk
└── README.md           # Este arquivo
```

## Exemplo para testar

Cole no campo de texto:

```
O aplicativo fecha sozinho toda vez que abro a tela inicial.
Meu boleto venceu e preciso de uma segunda via.
Quero meu dinheiro de volta, o produto chegou quebrado.
Bom dia! Vocês atendem aos sábados?
```

Resultado esperado: uma mensagem em cada área (suporte técnico, financeiro, reembolso e geral).

## Limitações conhecidas

- **VADER é feito para inglês.** Em português, o score tende a ficar perto de 0.00. Ele não influencia a classificação por área, que usa apenas as palavras-chave.
- **Busca por trecho de texto.** O código usa `palavra in mensagem`, então "talento" pode ser detectada como "lento". Uma melhoria é usar `nltk.word_tokenize` para separar as palavras.
- **Empates.** Se duas áreas têm a mesma pontuação, vence a primeira da lista `areas` no `app.py`.
- **Lista de palavras limitada.** Mensagens com vocabulário fora das listas caem em "geral".

## Como personalizar

Edite o dicionário `areas` no `app.py` para adicionar ou remover palavras-chave:

```python
areas = {
    "suporte técnico": ["erro", "bug", "travou", ...],
    "financeiro":      ["fatura", "boleto", ...],
    "reembolso":       ["reembolso", "estorno", ...],
}
```

## Próximos passos (para evoluir o projeto)

- Usar `nltk.word_tokenize` e remover *stopwords* em português.
- Trocar o VADER por um modelo de sentimento em português.
- Substituir as palavras-chave por um classificador treinado (ex.: Naive Bayes com scikit-learn).
- Permitir upload de um arquivo CSV com várias mensagens.

## Tecnologias

- [Streamlit](https://streamlit.io/): interface web em Python
- [NLTK](https://www.nltk.org/): processamento de linguagem natural (VADER)
