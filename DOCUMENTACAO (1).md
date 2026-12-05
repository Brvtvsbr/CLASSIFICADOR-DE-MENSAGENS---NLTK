# 📘 Documentação do Projeto: Classificador de Mensagens

Guia de estudo para iniciantes em NLP. Explica o código do `app.py` bloco a bloco, traz amostras de teste e um glossário.

---

## 1. Objetivo

Classificar mensagens de texto **por palavras-chave** em quatro áreas e agrupá-las na tela:

- `suporte técnico`
- `financeiro`
- `reembolso`
- `geral` (qualquer mensagem que não se encaixe nas anteriores)

Cada mensagem recebe um **score**: o número de palavras-chave encontradas na área escolhida.

---

## 2. Fluxo da aplicação

```
Usuário digita mensagens (uma por linha)
            │
            ▼
   Clica em "Analisar"
            │
            ▼
  Separa o texto em linhas
            │
            ▼
  Tokeniza cada linha (NLTK)
            │
            ▼
  Procura as palavras-chave de cada área
            │
            ▼
  Escolhe a área com mais palavras encontradas
  (nenhuma → "geral")
            │
            ▼
  Exibe label, score e palavras encontradas
```

---

## 3. O código bloco a bloco

### Bloco 1: Imports

```python
import streamlit as st
import nltk
```

`streamlit` cria a interface web. `nltk` é usado para **tokenizar** o texto.

### Bloco 2: Download dos dados de tokenização

```python
nltk.download('punkt')
nltk.download('punkt_tab')
```

O tokenizador precisa de dados auxiliares. O download acontece na primeira execução. O `punkt_tab` é o formato das versões mais novas do NLTK.

### Bloco 3: Palavras-chave por área

```python
areas = {
    "suporte técnico": ["erro", "bug", "travou", ...],
    "financeiro":      ["fatura", "boleto", ...],
    "reembolso":       ["reembolso", "estorno", ...],
}
```

É a **segmentação por área**. Cada área é uma chave e seu valor é a lista de palavras ou expressões que indicam essa área. Para melhorar a classificação, adicione palavras nas listas.

### Bloco 4: Interface

```python
texto = st.text_area("Mensagens (uma por linha):", height=200)

if st.button("Analisar"):
    ...
```

`st.text_area` cria a caixa de texto. `st.button` retorna `True` apenas no clique, então o processamento fica dentro do `if`.

### Bloco 5: Separar as mensagens

```python
mensagens = [linha.strip() for linha in texto.split("\n") if linha.strip()]
```

Divide o texto em linhas, remove espaços nas pontas e descarta linhas vazias.

### Bloco 6: Classificação

```python
tokens = nltk.word_tokenize(msg.lower(), language="portuguese")
texto_tokens = " " + " ".join(tokens) + " "
...
encontradas = [p for p in palavras if " " + p + " " in texto_tokens]
```

1. `msg.lower()` converte para minúsculas.
2. `word_tokenize` quebra a mensagem em palavras. Ex.: `"O app travou!"` → `["o", "app", "travou", "!"]`.
3. Os tokens são juntos de novo com um espaço em cada ponta. Procurar `" lento "` acha só a palavra inteira, então "talento" **não** é confundido com "lento".
4. Expressões como "nota fiscal" continuam funcionando.
5. A área com mais palavras encontradas vence. Se ninguém pontuar, fica em `"geral"`.

### Bloco 7: Exibição

```python
st.write(f"**Label:** {area} | **Score:** {score} | **Palavras:** ... → {msg}")
```

Mostra o label (área), o score (quantidade de palavras-chave) e quais palavras justificaram a escolha.

---

## 4. Amostras de teste

Cole no campo de texto, uma mensagem por linha.

### Suporte técnico
```
O aplicativo fecha sozinho toda vez que abro a tela inicial.
Esqueci minha senha e não consigo fazer login.
O sistema está muito lento hoje e deu falha ao salvar.
Preciso instalar o programa no meu computador novo, mas aparece um erro.
Meu acesso ao painel não funciona desde ontem.
```

### Financeiro
```
Meu boleto venceu e preciso de uma segunda via.
A cobrança do cartão veio duplicada neste mês.
Vocês emitem nota fiscal para pessoa jurídica?
Posso dividir o pagamento em mais parcelas?
Qual o valor da mensalidade do plano anual?
```

### Reembolso
```
Quero meu dinheiro de volta, o produto chegou quebrado.
Solicito o estorno da compra feita ontem.
Gostaria de devolver o produto e pedir reembolso.
Como faço o cancelamento do pedido para receber ressarcimento?
A devolução já foi aprovada, quando cai o estorno?
```

### Geral (fora das áreas)
```
Bom dia! Vocês atendem aos sábados?
Gostaria de saber o endereço da loja física.
Parabéns pelo atendimento, equipe nota dez!
Vocês têm parceria com universidades?
Obrigado pela ajuda, tenha uma ótima semana.
```

### Casos especiais para observar

| Mensagem | O que acontece |
|---|---|
| `Quero estorno do boleto pago` | Empate (1 palavra em financeiro, 1 em reembolso). Vence a primeira área da lista `areas`. |
| `Que talento esse atendente!` | Vai para **geral**. Com a tokenização, "talento" não é confundido com "lento". |
| `Meu cartao foi cobrado duas vezes` | Funciona sem acento, pois as listas têm versões sem acento. |
| `Os boletos chegaram atrasados` | Funciona porque "boletos" está na lista. Uma palavra fora da lista não seria encontrada. |

---

## 5. Limitações

| Limitação | Causa | Como melhorar |
|---|---|---|
| Variações de palavras não reconhecidas | Correspondência exata | Usar *stemming* (`RSLPStemmer`) |
| Empates favorecem a primeira área | Regra `>` no código | Definir critério de desempate |
| Vocabulário limitado | Lista fixa de palavras | Treinar um classificador com exemplos |
| Não entende negação | Só conta palavras | Modelos que consideram contexto |

---

## 6. Glossário de NLP

| Termo | Significado |
|---|---|
| **NLP** | Processamento de Linguagem Natural: ensinar computadores a trabalhar com texto. |
| **Classificação de texto** | Atribuir um rótulo (label) a um texto. |
| **Palavra-chave** | Palavra usada como pista para decidir a categoria. |
| **Tokenização** | Dividir o texto em palavras (tokens) ou frases. |
| **Token** | Cada pedaço do texto após a tokenização (palavra ou pontuação). |
| **Score** | Aqui, o número de palavras-chave encontradas na área escolhida. |
| **Stopwords** | Palavras muito comuns e pouco informativas ("de", "a", "o"). |
| **Stemming** | Reduzir palavras ao radical ("boletos" → "bolet"). |
| **Falso positivo** | Quando o app classifica algo numa área errada por coincidência. |

---

## 7. Próximos passos

1. Aplicar *stemming* para reconhecer variações das palavras.
2. Remover stopwords em português.
3. Criar mensagens rotuladas e treinar um **Naive Bayes** com scikit-learn.
4. Permitir upload de CSV com mensagens.
5. Exportar o resultado agrupado em CSV.
