import requests
from bs4 import BeautifulSoup
import pandas as pd

#Ueno statement before crisis
link = "https://www.ueno.com.py/en/2026/10/14/update-on-the-bcp-report-to-the-senate-and-its-statements-on-the-paraguayan-financial-system/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}

response = requests.get(link, headers=headers)
response.status_code #expect 200

#parse HTML
soup = BeautifulSoup(response.text, "html.parser")

#page title
soup.title

#all text
page_text = soup.get_text(" ", strip=True)
page_text

#relevant text only - want to remove navigation/footer
article = soup.find("div", class_="fas-section-header-text")
article_text = article.get_text(" ", strip=True)
article_text

#store article #1
data = []

#store data along its source, date, period (pre/post-crisis/other), etc... to compare w/ other docs
data.append([
    "Ueno Bank",
    "2026-10-14",
    "pre-crisis",
    "en",
    link,
    article_text
])

df_articles = pd.DataFrame(data, columns=["source", "date", "period", "language", "url", "text"])
df_articles


#save article to csv
df_articles.to_csv("ueno_articles.csv", index=False)

#second pre-crisis Ueno article
link2 = "https://www.ueno.com.py/en/2026/10/07/public-statement-from-ueno-bank/"
response2 = requests.get(link2, headers=headers)
response2.status_code
soup2 = BeautifulSoup(response2.text, "html.parser")
article2 = soup2.find("div", class_="fas-section-header-text")
article_text2 = article2.get_text(" ", strip=True)
article_text2

#add second article to our df
df_articles.loc[len(df_articles)] = [
    "Ueno Bank",
    "2026-10-07",
    "pre-crisis",
    "en",
    link2,
    article_text2
]

#inspect our articles 
df_articles[["source", "date", "period", "language"]]

#save updated dataset
df_articles.to_csv("ueno_articles.csv", index=False)

#third pre-crisis article, ueno's growth/customer base
link3 = "https://www.ueno.com.py/en/2026/09/07/whats-behind-the-fact-that-2-out-of-3-paraguayans-choose-ueno-bank/"
response3 = requests.get(link3, headers=headers)
response3.status_code
soup3 = BeautifulSoup(response3.text, "html.parser")
article3 = soup3.find("div", class_="fas-section-header-text")
article_text3 = article3.get_text(" ", strip=True)
article_text3

#add third article to our df
df_articles.loc[len(df_articles)] = [
    "Ueno Bank",
    "2026-09-07",
    "pre-crisis",
    "en",
    link3,
    article_text3
]

#inspect & save
df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#fourth pre-crisis article, capital strengthening
link4 = "https://www.ueno.com.py/en/2026/10/29/ueno-bank-announces-usd-100-million-capital-plan-to-strengthen-its-financial-position/"
response4 = requests.get(link4, headers=headers)
response4.status_code
soup4 = BeautifulSoup(response4.text, "html.parser")
article4 = soup4.find("div", class_="fas-section-header-text")
article_text4 = article4.get_text(" ", strip=True)
article_text4

#add to df
df_articles.loc[len(df_articles)] = [
    "Ueno Bank",
    "2026-10-29",
    "pre-crisis",
    "en",
    link4,
    article_text4
]

#check
df_articles[["source", "date", "period", "language"]]
#save
df_articles.to_csv("ueno_articles.csv", index=False)

#first post-crisis article, BCP's announcement of ueno's resolution
link5 = "https://www.bcp.gov.py/web/institucional/w/banco-central-inicia-el-procedimiento-de-resolucion-de-ueno-bank/"
response5 = requests.get(link5, headers=headers)
response5.status_code

#Returned 403. The BCP website sits behind a cloudfare authentication screen, playwright is another option.
#Firstly tried playwright using chromium.launch(headless=False)
#It got stuck behind the cloudfare screen, never completing authentication.
#Option 2: Connect playwright to Chrome via Chrome DevTools Protocol (CDP).
#using chromium.connect_over_cdp
#saving the script as collect_bcp.py

#loading the saved html in the collect_bcp.py script
with open("bcp_resolution.html", encoding="utf-8") as f:
    html5 = f.read()

soup5 = BeautifulSoup(html5, "html.parser")
soup5.title

#find paragraphs
paragraphs5 = soup5.select("p")
paragraphs5

#article text w/o empty paragraphs
article_text5 = " ".join([
    p.get_text(" ", strip=True)
    for p in paragraphs5
    if p.get_text(strip=True)
])

#article text
article_text5

#append BCP post-crisis article to df
df_articles.loc[len(df_articles)] = [
    "BCP",
    "2026-11-03",
    "post-crisis",
    "es",
    link5,
    article_text5
]

#inspect
df_articles[["source", "date", "period", "language"]]
#save
df_articles.to_csv("ueno_articles.csv", index=False)


#second post-crisis article: November 5 BCP announcement, guaranteed deposit payments
with open("bcp_payments_nov05.html", encoding="utf-8") as f:
    html6 = f.read()

soup6 = BeautifulSoup(html6, "html.parser")
soup6.title

paragraphs6 = soup6.select("p")
paragraphs6
#eligibility conditions are outside p tags, checking full article text for them

#full article text
page_text6 = soup6.get_text(" ", strip=True)
page_text6

#beginning and end of article
start = page_text6.find("PAGOS AL PRIMER GRUPO")
end = page_text6.find("Accesos directos", start)

#article text needed
article_text6 = page_text6[start:end].strip()
article_text6

#append to df
df_articles.loc[len(df_articles)] = [
    "BCP",
    "2026-11-05",
    "post-crisis",
    "es",
    "https://www.bcp.gov.py/web/institucional/w/comunicado-sobre-inicio-de-pagos-de-garantia-a-los-depositantes-de-ueno-bank-sa",
    article_text6
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#shifting to an independent news source, ABC Color - major Paraguay newspaper
#article on frozen accounts, BCP guarantees, and concerns on loans

#third post-crisis article
link7 = "https://www.abc.com.py/economia/2026/11/03/ueno-bank-bcp-explica-la-resolucion-y-que-va-a-pasar-ahora/"
response7 = requests.get(link7, headers=headers)
response7.status_code

#parse webpage
soup7 = BeautifulSoup(response7.text, "html.parser")

#title
soup7.title

#paragraphs
paragraphs7 = soup7.select("p")
print(len(paragraphs7))
[p.get_text(" ", strip=True) for p in paragraphs7[:10]]
#outside p tags, checking full article text

#article
article7 = soup7.find("article")
article_text7 = article7.get_text(" ", strip=True)
article_text7
#article7 does have the actual article, but comes with captions, promos, and links

#extract only article w/ headings
text7 = []

for element in article7.select("p, h2"):
    text = element.get_text(" ", strip=True)
    #exclude promo text and other article links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text7.append(text)

#combine into a string
article_text7 = " ".join(text7)
article_text7

#append to df
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-11-03",
    "post-crisis",
    "es",
    link7,
    article_text7
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Fifth pre-crisis article, lending and regulatory violations
#same news source, but pre-crisis, to compare its reporting
link8 = "https://www.abc.com.py/politica/2026/10/07/informe-secreto-del-bcp-revela-excesos-y-faltas-en-ueno-bank/"
response8 = requests.get(link8, headers=headers)
response8.status_code
soup8 = BeautifulSoup(response8.text, "html.parser")
soup8.title

#article
article8 = soup8.find("article")
elements8 = article8.select("p, h2")

#extract text
text8 = []

for element in elements8:
    text = element.get_text(" ", strip=True)
    #exclude unwanted text/links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text8.append(text)

#combine to a string
article_text8 = " ".join(text8)
article_text8

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-10-07",
    "pre-crisis",
    "es",
    link8,
    article_text8
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)


#Sixth pre-crisis article, early concerns
link9 = "https://www.abc.com.py/economia/2026/09/18/ruido-en-torno-al-sistema-financiero-preocupa-y-podria-ser-perjudicial-para-la-economia-advierte-exministro/"
response9 = requests.get(link9, headers=headers)
response9.status_code
soup9 = BeautifulSoup(response9.text, "html.parser")
soup9.title

#article
article9 = soup9.find("article")
elements9 = article9.select("p, h2")

#extract
text9 = []

for element in elements9:
    text = element.get_text(" ", strip=True)
    #exclude unwanted text/links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text9.append(text)

#combine to string
article_text9 = " ".join(text9)
article_text9

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-09-18",
    "pre-crisis",
    "es",
    link9,
    article_text9
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)


#Fourth post-crisis article, eligibility & uncertainties
link10 = "https://www.abc.com.py/economia/2026/11/05/bcp-inicia-pago-a-ahorristas-de-ueno-bank-quienes-cobran-primero-y-quienes-no/"
response10 = requests.get(link10, headers=headers)
response10.status_code
soup10 = BeautifulSoup(response10.text, "html.parser")
soup10.title

#article
article10 = soup10.find("article")
elements10 = article10.select("p, h2, li")

#extract
text10 = []

for element in elements10:
    text = element.get_text(" ", strip=True)
    #exclude unwanted text/links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text10.append(text)

#combine to string
article_text10 = " ".join(text10)
article_text10

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-11-05",
    "post-crisis",
    "es",
    response10.url,
    article_text10
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Fifth post-crisis article, paraguay's banking association
link11 = "https://www.abc.com.py/economia/2026/11/09/asoban-elogia-el-pago-a-ahorristas-de-ueno-pero-advierte-que-el-bcp-reacciono-tarde/"
response11 = requests.get(link11, headers=headers)
response11.status_code
soup11 = BeautifulSoup(response11.text, "html.parser")
soup11.title

#article
article11 = soup11.find("article")
elements11 = article11.select("p, h2, li")

#extract
text11 = []

for element in elements11:
    text = element.get_text(" ", strip=True)
    #exclude unwanted text/links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text11.append(text)

#combine
article_text11 = " ".join(text11)
article_text11

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-11-09",
    "post-crisis",
    "es",
    link11,
    article_text11
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Sixth post-crisis article, payment periods & resolution continued
link12 = "https://www.abc.com.py/economia/2026/11/18/crisis-ueno-bank-bcp-extiende-plazo-para-pagar-garantias-de-depositos-por-15-dias-mas/"
response12 = requests.get(link12, headers=headers)
response12.status_code
soup12 = BeautifulSoup(response12.text, "html.parser")
soup12.title

#article
article12 = soup12.find("article")
elements12 = article12.select("p, h2, li")

#extract
text12 = []

for element in elements12:
    text = element.get_text(" ", strip=True)
    #exclude unwanted text/links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text12.append(text)

#combine in one string
article_text12 = " ".join(text12)
article_text12

#append to df, inspect, save
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-11-18",
    "post-crisis",
    "es",
    link12,
    article_text12
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Seventh pre-crisis article, BCP on Fitch's assessment of Paraguay's economy
with open("bcp_fitch_sep30.html", encoding="utf-8") as f:
    html13 = f.read()

#parse
soup13 = BeautifulSoup(html13, "html.parser")
soup13.title

#inspect paragraphs
paragraphs13 = soup13.select("p")
paragraphs13
#sept 30 BCP article in p tags, extract

#extract paragraphs not empty
article_text13 = " ".join([
    p.get_text(" ", strip=True)
    for p in paragraphs13
    if p.get_text(strip=True)
])

article_text13

link13 = "https://www.bcp.gov.py/web/institucional/w/en-un-contexto-internacional-de-elevada-incertidumbre-fitch-mantiene-la-calificacion-de-paraguay-con-perspectiva-positiva"
#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "BCP",
    "2026-09-30",
    "pre-crisis",
    "es",
    link13,
    article_text13
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Eighth pre-crisis article, Ueno on compliance, supervision & transparency
link14 = "https://www.ueno.com.py/2026/09/08/ueno-bank-informa-a-la-opinion-publica/"
response14 = requests.get(link14, headers=headers)
response14.status_code
soup14 = BeautifulSoup(response14.text, "html.parser")
soup14.title

#article
article14 = soup14.find("div", class_="fas-section-header-text")

#extract, append, save
article_text14 = article14.get_text(" ", strip=True)
article_text14

df_articles.loc[len(df_articles)] = [
    "Ueno Bank",
    "2026-09-08",
    "pre-crisis",
    "es",
    link14,
    article_text14
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Seventh post-crisis article, BCP temporary financial relief
with open("bcp_mipymes_nov17.html", encoding="utf-8") as f:
    html15 = f.read()

#parse
soup15 = BeautifulSoup(html15, "html.parser")
soup15.title

#paragraphs
paragraphs15 = soup15.select("p")
paragraphs15
#relevant info in p tags

#extract paragraphs not empty
article_text15 = " ".join([
    p.get_text(" ", strip=True)
    for p in paragraphs15
    if p.get_text(strip=True)
])

article_text15

#append to df
link15 = "https://www.bcp.gov.py/es/web/institucional/w/banco-central-del-paraguay-dispuso-medidas-de-alivio-financiero-para-mipymes"

df_articles.loc[len(df_articles)] = [
    "BCP",
    "2026-11-17",
    "post-crisis",
    "es",
    link15,
    article_text15
]

#inspect and save
df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Ninth pre-crisis article, ABC on BCP's incomplete information about Ueno's lending practices
link16 = "https://www.abc.com.py/politica/2026/10/14/bcp-se-burlo-del-senado-al-ocultar-informes-claves-sobre-ueno/"
response16 = requests.get(link16, headers=headers)
response16.status_code
soup16 = BeautifulSoup(response16.text, "html.parser")
soup16.title

#article
article16 = soup16.find("article")
elements16 = article16.select("p, h2, li")

#extract
text16 = []

for element in elements16:
    text = element.get_text(" ", strip=True)
    #exclude unwanted text/links
    if text and not text.startswith(("Lea más:", "Unite al canal")):
        text16.append(text)

#combine to a string
article_text16 = " ".join(text16)
article_text16

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "ABC Color",
    "2026-10-14",
    "pre-crisis",
    "es",
    link16,
    article_text16
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)


#Tenth pre-crisis article, BCP on IMF's assessment of Paraguay's finance
link17 = "https://www.bcp.gov.py/es/web/institucional/w/el-fmi-destaco-la-resiliencia-de-la-economia-paraguaya-y-la-solidez-de-sus-fundamentos-macroeconomicos"

with open("bcp_imf_jul02.html", encoding="utf-8") as f:
    html17 = f.read()

#parse
soup17 = BeautifulSoup(html17, "html.parser")
soup17.title

#paragraphs
paragraphs17 = soup17.select("p")
paragraphs17

#extract paragraphs not empty
article_text17 = " ".join([
    p.get_text(" ", strip=True)
    for p in paragraphs17
    if p.get_text(strip=True)
    and not p.get_text(" ", strip=True).startswith("Puede leer")
])

article_text17

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "BCP",
    "2026-07-02",
    "pre-crisis",
    "es",
    link17,
    article_text17
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Another independent news source, Ultima Hora - paraguayan newspaper
#Eleventh pre-crisis article, BCP's confidential report to Senate
link18 = "https://www.ultimahora.com/bcp-entrego-informe-al-senado-en-sobre-cerrado-y-bajo-deber-de-secreto"

#request
response18 = requests.get(link18, headers=headers)
response18.status_code

#parse
soup18 = BeautifulSoup(response18.text, "html.parser")
soup18.title

#UH article's body
article_body18 = soup18.find("div", class_="RichTextArticleBody")

#get paragraphs/headings
elements18 = article_body18.find_all(["p", "h2"], recursive=False) #avoid nested content - embeds , etc. 

text18 = []

for element in elements18:
    text = element.get_text(" ", strip=True)
    #exlcude unrelated content
    if text and not text.startswith("Nota relacionada:"):
        text18.append(text)

#combine to a string
article_text18 = " ".join(text18)
article_text18

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "Última Hora",
    "2026-10-07",
    "pre-crisis",
    "es",
    link18,
    article_text18
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Eighth post-crisis article, customers unable to access money after resolution
link19 = "https://www.ultimahora.com/clientes-de-banco-reclaman-que-no-pueden-acceder-a-su-dinero-tras-medida-del-bcp"

#request
response19 = requests.get(link19, headers=headers)
response19.status_code

#parse
soup19 = BeautifulSoup(response19.text, "html.parser")
soup19.title

#UH article's body
article_body19 = soup19.find("div", class_="RichTextArticleBody")

#get paragraphs/headings
elements19 = article_body19.find_all(["p", "h2"], recursive=False) #avoid nested content - embeds, etc.

text19 = []

for element in elements19:
    text = element.get_text(" ", strip=True)
    #exclude unrelated content
    if text and not text.startswith("Nota relacionada:"):
        text19.append(text)

#combine to a string
article_text19 = " ".join(text19)
article_text19

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "Última Hora",
    "2026-11-03",
    "post-crisis",
    "es",
    link19,
    article_text19
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)


#Ninth post-crisis article, interest relief for Ueno borrowers
link20 = "https://www.ultimahora.com/ueno-bank-exoneran-intereses-de-tarjetas-y-prestamos-hasta-fin-de-noviembre"

#request
response20 = requests.get(link20, headers=headers)
response20.status_code

#parse
soup20 = BeautifulSoup(response20.text, "html.parser")
soup20.title

#UH article's body
article_body20 = soup20.find("div", class_="RichTextArticleBody")

#get paragraphs/headings
elements20 = article_body20.find_all(["p", "h2", "h3"], recursive=False) #avoid nested content - embeds, etc.

text20 = []

for element in elements20:
    text = element.get_text(" ", strip=True)
    #exclude unrelated content
    if text and not text.startswith("Nota relacionada:"):
        text20.append(text)

#combine to a string
article_text20 = " ".join(text20)
article_text20

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "Última Hora",
    "2026-11-12",
    "post-crisis",
    "es",
    link20,
    article_text20
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)

#Tenth post-crisis article, transfer of Ueno depositors to other banks
link21 = "https://www.ultimahora.com/caso-ueno-bcp-estima-traspasar-a-cerca-de-1-000-depositantes-y-cubrir-hasta-g-5-000-millones-por-cliente"

#request
response21 = requests.get(link21, headers=headers)
response21.status_code

#parse
soup21 = BeautifulSoup(response21.text, "html.parser")
soup21.title

#UH article's body
article_body21 = soup21.find("div", class_="RichTextArticleBody")

#get paragraphs/headings
elements21 = article_body21.find_all(["p", "h2", "h3"], recursive=False) #avoid nested content - embeds, etc.

#extract article text
text21 = []

for element in elements21:
    text = element.get_text(" ", strip=True)

    #exclude related articles
    if text and not text.startswith(("Nota relacionada:", "Lea más:", "Sepa más:")):
        text21.append(text)

#combine to a string
article_text21 = " ".join(text21)
article_text21

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "Última Hora",
    "2026-11-26",
    "post-crisis",
    "es",
    link21,
    article_text21
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)


#Eleventh post-crisis article, approaching BCP resolution deadline
link22 = "https://www.ultimahora.com/caso-ueno-plazo-de-resolucion-vence-esta-semana"

#request
response22 = requests.get(link22, headers=headers)
response22.status_code

#parse
soup22 = BeautifulSoup(response22.text, "html.parser")
soup22.title

#UH article's body
article_body22 = soup22.find("div", class_="RichTextArticleBody")

#get paragraphs/headings
elements22 = article_body22.find_all(["p", "h2", "h3"], recursive=False) #avoid nested content - embeds, etc.

text22 = []

for element in elements22:
    text = element.get_text(" ", strip=True)
    #exclude unrelated content
    if text and not text.startswith(("Nota relacionada:", "Lea más:", "Sepa más:", "Le puede interesar:")):
        text22.append(text)

#combine to a string
article_text22 = " ".join(text22)
article_text22

#remove empty final heading
article_text22 = article_text22.removesuffix(" ¿Adónde escribir?").strip()

#append, inspect, save
df_articles.loc[len(df_articles)] = [
    "Última Hora",
    "2026-11-30",
    "post-crisis",
    "es",
    link22,
    article_text22
]

df_articles[["source", "date", "period", "language"]]
df_articles.to_csv("ueno_articles.csv", index=False)



#Text Prep & EDA
#before preprocessing, check the current corpus
print("# of articles:", len(df_articles))
print("duplicate URLs:", df_articles["url"].duplicated().sum())
print("missing texts:", df_articles["text"].isna().sum())

#article lengths
df_articles["word_count"] = df_articles["text"].fillna("").str.split().str.len()

#inspect lengths
df_articles[["source", "date", "period", "language", "word_count"]]

#preprocessing
#text_clean col w/ no whitespace
df_articles["text_clean"] = (
    df_articles["text"]
    .fillna("")
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

#inspect corpus
print("# of articles:", len(df_articles))
print("duplicate URLs:", df_articles["url"].duplicated().sum())
print("empty texts:", (df_articles["text_clean"] == "").sum())
print("total words:", df_articles["word_count"].sum())

#inspect df
df_articles[["source", "language", "word_count", "text_clean"]]

#corpus is clean and ready to go

#NLP Preprocessing
#Tokenization
#each article into individual tokens via regex
import re

#tokenize article text
def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower()) #extract every word from a string, convert to lowercase, and returns as a list

#apply to all saved articles in our corpus
df_articles["tokens"] = df_articles["text_clean"].apply(tokenize)

#count of tokens per article
df_articles["token_count"] = df_articles["tokens"].apply(len)

#inspect df
df_articles[["source", "language", "word_count", "token_count"]]


#Remove stopwords, both english and spanish since our corpus has both languages
#using NLTK
import nltk
from nltk.corpus import stopwords
nltk.download("stopwords")

#english + spanish stopwords
stop_en = set(stopwords.words("english"))
stop_es = set(stopwords.words("spanish"))

#english stopwords
len(stop_en)
#spanish stopwords
len(stop_es)

#stopword removal based on language
def remove_stopwords(tokens, language):
    stops = stop_en if language == "en" else stop_es
    return [word for word in tokens if word not in stops]

#apply to each article in corpus
df_articles["tokens_filtered"] = df_articles.apply(lambda row: remove_stopwords(row["tokens"], row["language"]),axis=1)

#remaining token count
df_articles["filtered_count"] = df_articles["tokens_filtered"].apply(len)

#inspect df
df_articles[["source", "language", "token_count", "filtered_count"]]

#preprocessing working - removing common words, keeping meaningful ones for our analysis


#NLP Analysis
#word frequency analysis - top 20 most frequest words per language
from collections import Counter

#most frequent words (spanish)
words_es = []

for tokens in df_articles[df_articles["language"] == "es"]["tokens_filtered"]:
    words_es.extend([word for word in tokens if word.isalpha()])

freq_es = Counter(words_es)

#top 20
freq_es.most_common(20)

#most frequent words (english)
words_en = []

for tokens in df_articles[df_articles["language"] == "en"]["tokens_filtered"]:
    words_en.extend([word for word in tokens if word.isalpha()])

freq_en = Counter(words_en)

#top 20
freq_en.most_common(20)

#word frequency showing some observations like: bcp, ueno, resolucision, depositos, garantia dominating spanish -- regulatory, capital, related, financial , framework dominating english
#these both have organizations names, which are expected, however want to take into account for later if want to distinguish from words revealing the narrative



#RQ1: How did the vocabulary change before and after November 2nd?

#spanish word freqs pre- and post-crisis
#compare Spanish vocabulary before and after the crisis
#word occurencies per 1000 tokens

df_es = df_articles[df_articles["language"] == "es"]

for period in ["pre-crisis", "post-crisis"]:
    words = []

    #collect words for each period
    for tokens in df_es[df_es["period"] == period]["tokens_filtered"]:
        words.extend([word for word in tokens if word.isalpha()])

    #calculate frequencies
    freq = Counter(words)
    total = len(words)

    print("\n", period)
    print("# of articles:", len(df_es[df_es["period"] == period]))
    print("total # of tokens:", total)

    #top 15 words per 1,000 tokens
    for word, count in freq.most_common(15):
        print(word, round(count/total*1000, 2))

#pre-crisis emphasizes: grupo, vazquez, empresas, informe, operaciones, superintendencia, supervision
#post-crisis emphasizes: depositos, depositantes, pago, resolucion, proceso, garantia, plazo, activos

#before November 2nd, the documents place strong emphasis on regulatory scrutiny and alledge related-party loans. 
#after Novembber 2nd, the emphasisis is on bank resolution, depositor protection, recovery procedures

#words that increased/decreased the most
#excluding insitution names to focus on crisis language
#word frequencies, pre- and post-crisis
freq_pre = Counter()
freq_post = Counter()

for tokens in df_es[df_es["period"] == "pre-crisis"]["tokens_filtered"]:
    freq_pre.update(word for word in tokens if word.isalpha())

for tokens in df_es[df_es["period"] == "post-crisis"]["tokens_filtered"]:
    freq_post.update(word for word in tokens if word.isalpha())

#total # of tokens in each period
total_pre = sum(freq_pre.values())
total_post = sum(freq_post.values())

#exclude ueno + bcp names
exclude = {"ueno", "bank", "sa", "bcp"}

#calculate frequency changes
changes = []

for word in set(freq_pre) | set(freq_post):
    if word in exclude or freq_pre[word] + freq_post[word] < 5:
        continue

    pre_rate = freq_pre[word]/total_pre*1000
    post_rate = freq_post[word]/total_post*1000

    changes.append([
        word,
        round(pre_rate, 2),
        round(post_rate, 2),
        round(post_rate - pre_rate, 2)
    ])

#organize results
df_changes = pd.DataFrame(changes, columns=["word", "pre_per_1000", "post_per_1000", "change"])
df_changes = df_changes.sort_values("change", ascending=False)

#inspect largest increases/decreases

#increased most after the crisis:
print(df_changes.head(15).to_string(index=False))
#decreased most after the crisis
print(df_changes.tail(15).sort_values("change").to_string(index=False))


#seeing a translation from investigations into allegations of irregularities in regulation and towards crisis and recovery for depositors
#words like resolucion increased by almost 12 occurences per 1k tokens -- grupo, decreased almost by 10 occurences
#since the pre/post groups have mixed sources, want to check if this pattern happens in ABC color alone as well

#ABC Color articles only
df_abc = df_articles[df_articles["source"] == "ABC Color"]

freq_abc_pre = Counter()
freq_abc_post = Counter()

#pre-crisis words
for tokens in df_abc[df_abc["period"] == "pre-crisis"]["tokens_filtered"]:
    freq_abc_pre.update(word for word in tokens if word.isalpha() and len(word) > 1)

#post-crisis words
for tokens in df_abc[df_abc["period"] == "post-crisis"]["tokens_filtered"]:
    freq_abc_post.update(word for word in tokens if word.isalpha() and len(word) > 1)

#total tokens per period
total_abc_pre = sum(freq_abc_pre.values())
total_abc_post = sum(freq_abc_post.values())

#exclude ueno, bcp
exclude = {"ueno", "bank", "sa", "bcp"}

#calculate frequency changes
abc_changes = []

for word in set(freq_abc_pre) | set(freq_abc_post):
    if word in exclude or freq_abc_pre[word] + freq_abc_post[word] < 5:
        continue

    pre_rate = freq_abc_pre[word]/total_abc_pre*1000
    post_rate = freq_abc_post[word]/total_abc_post*1000

    abc_changes.append([
        word,
        round(pre_rate, 2),
        round(post_rate, 2),
        round(post_rate - pre_rate, 2)
    ])

#organize results
df_abc_changes = pd.DataFrame(
    abc_changes,
    columns=["word", "pre_per_1000", "post_per_1000", "change"]
).sort_values("change", ascending=False)

#results
df_abc_changes

#ABC color's coverage shifted from investigations, loans, and regulations towards depositor protection and the resolution
#visualize ABC Color's vocabulary shift using matplotlib
import matplotlib.pyplot as plt

#top 8 increases/decreases
top_increases = df_abc_changes.head(8)
top_decreases = df_abc_changes.tail(8)

#combine and sort by change
plot_data = pd.concat([top_increases, top_decreases])
plot_data = plot_data.sort_values("change")

#plot vocabulary changes
colors = ["red" if x < 0 else "blue" for x in plot_data["change"]]
plot_data.plot.barh(x="word", y="change", color=colors, legend=False)

plt.axvline(0, color="black")
plt.xlabel("Change per 1,000 tokens")
plt.ylabel("Word")
plt.title("ABC Color: Vocabulary Pre- vs Post-Crisis")
plt.show()


#TF-IDF Analysis
#identify words important to individual docs
#starting with the 18 spanish articles
from sklearn.feature_extraction.text import TfidfVectorizer

#select articles in spanish
df_es = df_articles[df_articles["language"] == "es"].copy()

#prep filtered text
df_es["text_tfidf"] = df_es["tokens_filtered"].apply(lambda tokens: " ".join(word for word in tokens if word.isalpha() and len(word) > 1))

#calculate TF-IDF
vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(df_es["text_tfidf"])

#inspect results:
#matrix shape
tfidf.shape
#number of articles
tfidf.shape[0]
#unique terms:
tfidf.shape[1]

#most important words in an article - top 10 highest scoring TF-IDF terms in the first Spanish article
#TF-IDF scores for the first article
scores = tfidf[0].toarray()[0]

#corresponding words
words = vectorizer.get_feature_names_out()

#top 10 terms
top_words = pd.Series(scores, index=words).sort_values(ascending=False).head(10)
df_es.iloc[0][["source", "date", "period"]]
top_words

#TF-IDF terms in ABC Color articles - compare pre and post crisis articles to see how they differ
#reset index to match TF-IDF matrix positions
df_es = df_es.reset_index(drop=True)

#one ABC Color article from pre- and post-crisis
for period in ["pre-crisis", "post-crisis"]:
    #find article
    i = df_es[(df_es["source"] == "ABC Color") &
              (df_es["period"] == period)].index[0]
    #top 10 TF-IDF terms
    scores = tfidf[i].toarray()[0]
    top_words = pd.Series(scores, index=words).sort_values(ascending=False).head(10)
    print("\n", period, "-", df_es.loc[i, "date"])
    print(top_words)

#TF-IDF shows the same pattern, in general, than the previous vocabulary analysis
#pre-crisis: vazquez, grupo, superintendencia, operaciones
#post-crisis: ahorristas, activos, pasivos, procedimento, resolucion
#some less informative terms: sa, sic, pagina -- to keep in mind for cleaning


#TF-IDF across all ABC Color articles - top 5 terms
#remove less informative terms
extra_stop = ["sa", "sic", "página", "nº", "ueno", "bank"]

#recalculate TF-IDF
vectorizer = TfidfVectorizer(stop_words=extra_stop)
tfidf = vectorizer.fit_transform(df_es["text_tfidf"])
words = vectorizer.get_feature_names_out()

#articles
df_abc_tfidf = df_es[df_es["source"] == "ABC Color"]

#top TF-IDF terms across ABC Color articles
df_abc_tfidf = df_es[df_es["source"] == "ABC Color"].sort_values("date")

for i, row in df_abc_tfidf.iterrows():
    scores = tfidf[i].toarray()[0]
    top_words = pd.Series(scores, index=words).sort_values(ascending=False).head(5)
    print(row["date"], "-", row["period"], ":", ", ".join(top_words.index))

#pre-crisis: superintendencia, operaciones, grupo, vazquez -- regulatory scrutiny and allegations
#post-crisis: ahorristas, activos, pasivos, pagos, plazo, resolucion -- resolution and depositor protection

#Average TF-IDF scores per period across ABC Color articles
#update stopwords
extra_stop = ["sa", "sic", "página", "nº", "ueno", "bank", "www", "py", "gov"]

#recalculate TF-IDF
vectorizer = TfidfVectorizer(stop_words=extra_stop)
tfidf = vectorizer.fit_transform(df_es["text_tfidf"])
words = vectorizer.get_feature_names_out()

#average TF-IDF scores for ABC Color
df_abc_tfidf = df_es[df_es["source"] == "ABC Color"]

scores_abc = pd.DataFrame(
    tfidf[df_abc_tfidf.index].toarray(),
    columns=words,
    index=df_abc_tfidf.index
)

scores_abc["period"] = df_abc_tfidf["period"]

#average by period
avg_tfidf = scores_abc.groupby("period").mean()

#top 10 pre-crisis
print(avg_tfidf.loc["pre-crisis"].nlargest(10))

#top 10 post-crisis
print(avg_tfidf.loc["post-crisis"].nlargest(10))

#further reinforcing the pattern
#pre-crisis: grupo, vazquez, operaciones, informe, superintendencia -- secrutiny/irregularities
#post-crisis: ahorristas, resolucion, proceso, plazo, activos, pasivos -- depistors/resolution


#visualization of TF-IDF differences
#compare average TF-IDF scores by most important in both pre- and post- crisis

#top 6 terms from each period
top_pre = avg_tfidf.loc["pre-crisis"].nlargest(6).index
top_post = avg_tfidf.loc["post-crisis"].nlargest(6).index

#combine terms w/o duplicates
top_terms = top_pre.union(top_post)

#prep comparison
tfidf_plot = avg_tfidf.loc[["pre-crisis", "post-crisis"], top_terms].T

#plot comparison
tfidf_plot.plot.barh(color=["red", "blue"])
plt.xlabel("Average TF-IDF Score")
plt.ylabel("Word")
plt.title("ABC Color: Average TF-IDF Pre- vs Post- Crisis")
plt.show()

#Good analysis of individual words, but want to look into two word phrases, bigrams, to see how words appear together
#ABC Color

from sklearn.feature_extraction.text import CountVectorizer

#compare bigrams pre- and post- crisis
for period in ["pre-crisis", "post-crisis"]:

    texts = df_abc_tfidf[df_abc_tfidf["period"] == period]["text_tfidf"]

    #count two-word combinations
    bigram_vectorizer = CountVectorizer(ngram_range=(2, 2))
    bigram_matrix = bigram_vectorizer.fit_transform(texts)

    #bigram frequencies
    counts = bigram_matrix.sum(axis=0).A1
    bigrams = pd.Series(counts, index=bigram_vectorizer.get_feature_names_out())

    print("\n", period)
    print(bigrams.sort_values(ascending=False).head(10).to_string())

#bigram analysis further reinforces the shift in vocabulary
#pre-crisis: grupo vazquez, mowi sa, hendy sa, superintendencia, bancos -- corporate relationships and regulations
#post-crisis: activos pasivos, garantia depositos, fondo garantia, procedimiento resolution -- resolution process and depositor protection

#bigram frequency across article -- how many ABC color articles have each bigram
#count of articles per bigram
for period in ["pre-crisis", "post-crisis"]:

    texts = df_abc_tfidf[df_abc_tfidf["period"] == period]["text_tfidf"]

    #count each bigram only once per article
    bigram_vectorizer = CountVectorizer(ngram_range=(2, 2), binary=True)
    bigram_matrix = bigram_vectorizer.fit_transform(texts)

    #calculate document frequencies
    counts = bigram_matrix.sum(axis=0).A1
    bigrams = pd.Series(counts, index=bigram_vectorizer.get_feature_names_out())

    #exclude bank name
    bigrams = bigrams.drop("ueno bank", errors="ignore")

    print("\n", period, "-", len(texts), "articles")
    print(bigrams.sort_values(ascending=False).head(10).to_string())

#pre-crisis: fondos publicos appear in all 3 ABC Color articles -- references to political/regulatory figures recurring
#post-crisis: garantia depositos, fondo garantia, banca matriz in 3 of 4 articles -- recurring covereage of depositor protection and resolution
#in both periods: banco central, central paraguay, and paraguay bcp -- less useful for distinguishing periods

#distinctive bigrams
#% of articles w/ each bigram pre- and post-crisis
#bigram across ABC Color articles
vectorizer_bigram = CountVectorizer(ngram_range=(2, 2), binary=True)
X_bigram = vectorizer_bigram.fit_transform(df_abc_tfidf["text_tfidf"])

#make a df
bigram_df = pd.DataFrame(
    X_bigram.toarray(),
    columns=vectorizer_bigram.get_feature_names_out(),
    index=df_abc_tfidf.index
)

bigram_df["period"] = df_abc_tfidf["period"]

#proportion of articles containing each bigram
bigram_rates = bigram_df.groupby("period").mean().T

#keep the bigrams appearing in at least 50% the articles of a period
bigram_rates = bigram_rates[
    (bigram_rates["pre-crisis"] >= 0.5) |
    (bigram_rates["post-crisis"] >= 0.5)
]

#calculate difference
bigram_rates["change"] = bigram_rates["post-crisis"] - bigram_rates["pre-crisis"]

#bigrams more common post-crisis
print(bigram_rates.sort_values("change", ascending=False).head(10).round(2))

#bigrams more common pre-crisis
print(bigram_rates.sort_values("change").head(10).round(2))

#post-crisis: ahorristas ueno, garantia depositos, fondo garantia in 3/4 articles but none of the pre-crisis ones
#pre-crisis: fondos publicos, santiago pena, presidente santiago in all 3 articles, but none post-crisis
#further reinforcing that ABC Color's coverage went from political and regulatory scrutiny towards depositor protection and resolution


#Cosine Similarity
#we saw how similar articles were to another based on vocabulary
#we delve into whether pre-crisis articles are more similar to other pre-crisis articles and post-crisis articles to other post-crisis articles
from sklearn.metrics.pairwise import cosine_similarity

#ABC Color articles by date
df_abc_sim = df_abc_tfidf.sort_values("date")

#calculate similarity using TF-IDF
similarity = cosine_similarity(tfidf[df_abc_sim.index])

#similarity table
labels = df_abc_sim["date"] + " (" + df_abc_sim["period"] + ")"

df_similarity = pd.DataFrame(
    similarity,
    index=labels,
    columns=labels
)

df_similarity

#compare similarities within/between periods
#pre vs pre
#post vs post
#pre vs post
#average cosine similarity
periods = df_abc_sim["period"].tolist()

pre_sim = []
post_sim = []
between_sim = []

#compare each pair of articles
for i in range(len(periods)):
    for j in range(i + 1, len(periods)):
        score = similarity[i, j]

        if periods[i] == periods[j] == "pre-crisis":
            pre_sim.append(score)
        elif periods[i] == periods[j] == "post-crisis":
            post_sim.append(score)
        else:
            between_sim.append(score)

#average similarities
print("Pre vs. Pre:", round(sum(pre_sim)/len(pre_sim), 3))
print("Post vs. Post:", round(sum(post_sim)/len(post_sim), 3))
print("Pre vs. Post:", round(sum(between_sim)/len(between_sim), 3))

#cosine similarity heatmap
import seaborn as sns

sns.heatmap(df_similarity, annot=True, cmap="Blues", fmt=".2f")
plt.title("ABC Color: Article Similarity Pre- vs. Post- Crisis")
plt.xticks(rotation=20, ha="right")
plt.show()

#october 7 and 14: two pre-crisis articles show highest similarity between different articles -- substantial overlap in their coverage
#post-crisis articles: november 3 shows some similarity, with many subsequent articles
#across periods: most similarities are low, there is an evident change in vocabulary used to cover Ueno


#How important words are actually used in sentences
#'informe' before the crisis and 'garantia' after crisis
#keywords in their original context
keywords = {"pre-crisis": "informe", "post-crisis": "garantía"}

for period, keyword in keywords.items():
    print("\n", period, "-", keyword)
    articles = df_abc_tfidf[df_abc_tfidf["period"] == period]

    for _, row in articles.iterrows():
        #split original text into sentences
        sentences = re.split(r"(?<=[.!?])\s+", row["text_clean"])
        #find sentences containing keyword
        matches = [s for s in sentences if keyword in s.lower()]
        if matches:
            print("\n", row["date"])
            print(matches[0][:400])

#pre-crisis: ABC Color dicusses regulatory reports, allegations in lending, and requesting information from Senate
#post-crisis: coverage shifts towards guarantees, payments, and deadlines

#framing across articles - two narrative frames: regulatory scrutiny and depositor protection
#calculating how often these terms appear per 1000 tokens in each ABC Color article
#words associated with each frame
frames = {
    "Regulatory scrutiny": ["informe", "informes", "supervisión", "operaciones", "vinculadas", "límites"],
    "Depositor protection": ["garantía", "depósitos", "depositantes", "ahorristas", "pago", "pagos", "resolución", "plazo"]
}

#frame frequencies per article
df_frames = df_abc_tfidf.copy()

for frame, terms in frames.items():
    df_frames[frame] = df_frames["tokens_filtered"].apply(lambda tokens: sum(word in terms for word in tokens)/len(tokens)*1000)

#comparison of average frequencies by period
df_frames.groupby("period")[["Regulatory scrutiny", "Depositor protection"]].mean().round(2)

#regulatory scrutiny is much more prominent pre-November 2nd
#depositor protection becomes dominant afterwards

#visualizing the shift
#average framing by period
frame_plot = df_frames.groupby("period")[["Regulatory scrutiny", "Depositor protection"]].mean()

#prep plotting
frame_plot = frame_plot.loc[["pre-crisis", "post-crisis"]].T

#plot comparison
frame_plot.plot.bar(color=["red", "blue"])
plt.xlabel("Narrative Frame")
plt.ylabel("Average Occurrences per 1,000 Tokens")
plt.title("ABC Color: Narrative Framing Pre- vs Post- Crisis")
plt.xticks(rotation=0)
plt.show()


#Topic Modeling using NMF
#to identify groups of words frequently occuring together w/o specifying topics beforehand
#using our TF-IDF matrix of 18 Spanish articles and exploring three topics
from sklearn.decomposition import NMF

#identify 3 topics
nmf = NMF(n_components=3, random_state=123)

#fit topic model using TF-IDF
topic_scores = nmf.fit_transform(tfidf)

#top 10 words for each topic
for i, topic in enumerate(nmf.components_):
    top_words = topic.argsort()[-10:][::-1]
    print("\nTopic", i + 1)
    print(", ".join(words[top_words]))

#bank resolution: resolucion, depositantes, pago, garania, activos -- resolution procedures and depositor protection
#regulatory scrutiny: grupo, vazquez, supervision, informe, operaciones -- investigations, regulatory oversight, alleged irregularities
#financial stability: crecimiento, fmi, solido, inflacion, calificacion -- broader economic conditions/financial system stability

#three topics with the highest score
df_es["topic"] = topic_scores.argmax(axis=1) + 1
print(df_es[["source", "date", "period", "topic"]].sort_values("date").to_string(index=False))

#bank resolution: all 11 post-crisis articles in spanish
#regulatory scrutiny: 5 pre-crisis articles
#financial stability: 2 pre-crisis articles from the BCP

#summarize number of articles belonging to each topic pre- and post-crisis
topic_counts = pd.crosstab(df_es["period"], df_es["topic"])
topic_counts.columns = ["Bank resolution", "Regulatory scrutiny", "Financial stability"]
topic_counts

#compare ABC Color topics
df_abc_topics = df_es[df_es["source"] == "ABC Color"]
pd.crosstab(df_abc_topics["period"], df_abc_topics["topic"])

#visualization of topic distribution
#topics by period
topic_plot = topic_counts.loc[["pre-crisis", "post-crisis"]]

#plot
topic_plot.plot.bar(stacked=True, color=["blue", "red", "gray"])
plt.xlabel("Period")
plt.ylabel("Number of Articles")
plt.title("NMF Topic Distribution Pre- vs Post- Crisis")
plt.xticks(rotation=0)
plt.show()


#How did the bank itself communicate pre-crisis?
#Ueno bank's messaging
df_ueno = df_articles[df_articles["source"] == "Ueno Bank"].sort_values("date")

#inspect statements
for _, row in df_ueno.iterrows():
    print("\n", row["date"], "-", row["language"])
    print(row["text_clean"])

#Ueno's communications go from promoting growth/accessibility to defending regulatory compliance and reassurance

#BCP's post crisis messaging
#BCP post-crisis statements
df_bcp = df_articles[
    (df_articles["source"] == "BCP") &
    (df_articles["period"] == "post-crisis")
].sort_values("date")

#inspect statements
for _, row in df_bcp.iterrows():
    print("\n", row["date"], "-", row["language"])
    print(row["text_clean"])

#BCP uses similar language to reassure the people, and preserve confidence in Paraguay's financial system

#trust and confidence language:
#select institutional statements
df_institutions = df_articles[
    (df_articles["source"] == "Ueno Bank") |
    ((df_articles["source"] == "BCP") & (df_articles["period"] == "post-crisis"))
].sort_values("date")

#references to trust and confidence
keywords = ["confianza", "confidence", "trust"]

for _, row in df_institutions.iterrows():
    sentences = re.split(r"(?<=[.!?])\s+", row["text_clean"])
   
    matches = [
        s for s in sentences
        if any(word in s.lower() for word in keywords)
    ]
    print("\n", row["source"], "-", row["date"])
    print("Matches:", len(matches))

    for sentence in matches[:2]:
        print(sentence)

#the two institutions communicated confidence differently
#Ueno centered on confidence in themselves -- the september  8 article emphasizes the trust of its 3M+ customers. The october 8 article emphasizes protecting the confidence depositors and investors have on them.
#BCP centered on the confidence in the financial system -- the nobember 3 article emphasizes the protecting the confidence in Paraguay's financial system during resolution. 


#summarzing the data
#articles by source and period
source_counts = pd.crosstab(
    df_articles["source"],
    df_articles["period"],
    margins=True
)

source_counts

#language distribution
#articles by language and period
language_counts = pd.crosstab(
    df_articles["language"],
    df_articles["period"],
    margins=True
)

language_counts

#article length differences
#ABC Color article lengths by period
df_abc_lengths = df_articles[df_articles["source"] == "ABC Color"]

#word counts
df_abc_lengths.groupby("period")["word_count"].agg(["count", "mean", "median", "sum"]).round(1)