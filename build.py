# -*- coding: utf-8 -*-
"""Builds businessexit.eu into dist/."""
import os, shutil
import core, art
from core import page, PLATFORM, esc
from content import JOURNEY, QUESTIONS, SITUATIONS, AFTER


def plink(text, path):
    url = PLATFORM + path
    return '%s (<a href="%s" rel="noopener">%s</a>)' % (text, url, url)


def blocks_html(blocks):
    return "".join("<h2>%s</h2>%s" % (esc(h), b) for h, b in blocks)


def rows(items, base, key="title", sub="stand"):
    out = []
    for i, it in enumerate(items):
        out.append('<li><span class="no">%02d</span><div><a href="%s%s/">%s</a><p>%s</p></div></li>'
                   % (i + 1, base, it["slug"], esc(it.get(key) or it.get("q")), esc(it.get(sub) or it["meta"])))
    return '<ul class="rows">%s</ul>' % "".join(out)


def home():
    body = f"""
<p class="eyebrow">Selling a company, from the seller's side</p>
<h1>The part nobody writes down</h1>
<p class="stand">Most material about selling a business is written for the people buying one, or for the advisers arranging it. This site is written for the owner: what the process feels like from the inside, what is decided when, and where the regret usually comes from.</p>
{art.art("road", "Nine stages. The first one takes the longest and is the only one that happens entirely in the owner's head.")}
<h2>The journey, in nine stages</h2>
{rows(JOURNEY, "/journey/")}
<h2>Questions that come up first</h2>
{rows(QUESTIONS[:5], "/questions/", key="q", sub="meta")}
<p><a href="/questions/">All ten questions</a></p>
<div class="block">
<h3>Where the transactions happen</h3>
<p>This site describes the process. Companies actually offered for sale across Europe, and the buyers currently searching, are listed at {plink("Businessforsale.eu", "/online-business-for-sale")}.</p>
</div>
<h2>Situations owners recognise</h2>
{rows(SITUATIONS[:3], "/situations/")}
<p><a href="/situations/">All six situations</a> &middot; <a href="/after/">What happens afterwards</a></p>
"""
    page("/", "Business Exit: selling a company, from the seller's side",
         "What selling a company involves for the owner: nine stages from the first doubt to the handover, the questions owners ask, common situations and life afterwards.",
         body, "1.0")


def journey():
    body = f"""
<p class="eyebrow">Section one</p>
<h1>The journey</h1>
<p class="stand">Nine stages, in the order they happen. The stages are not equal in length: the first can take a year, the fourth a fortnight, and the last one always runs longer than planned.</p>
{art.art("hourglass", "Time is the resource a seller cannot add at the end of the process.")}
{rows(JOURNEY, "/journey/")}
"""
    page("/journey/", "The nine stages of selling a company",
         "Selling a company in nine stages from the seller's side: deciding, preparing, valuing, going to market, meeting buyers, offers, investigation, signing and handover.",
         body, "0.9")
    for i, it in enumerate(JOURNEY):
        figure = art.art(*it["art"]) if it.get("art") else ""
        pull = '<p class="pull">%s</p>' % esc(it["pull"]) if it.get("pull") else ""
        nav = []
        if i > 0:
            nav.append('<a href="/journey/%s/">Previous stage</a>' % JOURNEY[i - 1]["slug"])
        else:
            nav.append('<a href="/journey/">All stages</a>')
        if i < len(JOURNEY) - 1:
            nav.append('<a href="/journey/%s/">Next stage</a>' % JOURNEY[i + 1]["slug"])
        else:
            nav.append('<a href="/after/">What happens afterwards</a>')
        body = f"""
<p class="eyebrow">Stage {i+1} of 9</p>
<h1>{esc(it["title"])}</h1>
<p class="stand">{esc(it["stand"])}</p>
{figure}
{blocks_html(it["blocks"])}
{pull}
<div class="next">{''.join(nav)}</div>
"""
        page("/journey/%s/" % it["slug"], it["title"], it["meta"], body, "0.7", stage=i + 1)


def questions():
    body = f"""
<p class="eyebrow">Section two</p>
<h1>Questions owners ask</h1>
<p class="stand">Ten questions that come up in almost every first conversation, answered without the hedging that usually surrounds them.</p>
{art.art("scales", "Most of these questions are really about the same thing: how much certainty is being traded for how much time.")}
{rows(QUESTIONS, "/questions/", key="q", sub="meta")}
"""
    page("/questions/", "Ten questions owners ask before selling",
         "Ten questions owners ask before selling a company: is it sellable, when is the right moment, who buys, how long it takes, and what happens to the team.",
         body, "0.9")
    for i, it in enumerate(QUESTIONS):
        paras = "".join("<p>%s</p>" % esc(p) for p in it["a"])
        others = [o for o in QUESTIONS if o["slug"] != it["slug"]][:4]
        more = "".join('<li><a href="/questions/%s/">%s</a></li>' % (o["slug"], esc(o["q"])) for o in others)
        body = f"""
<p class="eyebrow">Question {i+1} of 10</p>
<h1>{esc(it["q"])}</h1>
{paras}
<div class="block"><h3>Other questions</h3><ul>{more}</ul></div>
<div class="next"><a href="/questions/">All questions</a><a href="/journey/">The nine stages</a></div>
"""
        page("/questions/%s/" % it["slug"], it["q"].rstrip("?"), it["meta"], body, "0.6")


def situations():
    body = f"""
<p class="eyebrow">Section three</p>
<h1>Situations</h1>
<p class="stand">Six patterns that recur in owner-managed companies. They are descriptions of typical circumstances rather than accounts of particular businesses, and most owners recognise at least one of them.</p>
{art.art("doors", "Each situation has more than one way out, and selling in full is only one of them.")}
{rows(SITUATIONS, "/situations/")}
"""
    page("/situations/", "Six situations that lead owners to sell",
         "Six recurring situations in owner-managed companies: the tired owner, the grown side project, founders who disagree, one-channel dependence and the unexpected offer.",
         body, "0.9")
    for it in SITUATIONS:
        others = [o for o in SITUATIONS if o["slug"] != it["slug"]][:3]
        more = "".join('<li><a href="/situations/%s/">%s</a></li>' % (o["slug"], esc(o["title"])) for o in others)
        body = f"""
<p class="eyebrow">Situation</p>
<h1>{esc(it["title"])}</h1>
<p class="stand">{esc(it["stand"])}</p>
{blocks_html(it["blocks"])}
<div class="block"><h3>Other situations</h3><ul>{more}</ul></div>
<div class="next"><a href="/situations/">All situations</a><a href="/journey/getting-ready/">Getting the company ready</a></div>
"""
        page("/situations/%s/" % it["slug"], it["title"], it["meta"], body, "0.6")


def after():
    body = f"""
<p class="eyebrow">Section four</p>
<h1>Afterwards</h1>
<p class="stand">The sale is not the end of the arrangement. Deferred payments, an earn-out, a non-compete and a support period keep both parties connected for months or years, and the period after signing has its own difficulties.</p>
{art.art("circle", "For most owners, selling is a stage rather than a conclusion.")}
{rows(AFTER, "/after/")}
"""
    page("/after/", "After the sale: earn-out, non-compete and what changes",
         "What happens after a company is sold: living through an earn-out, the non-compete clause, the adjustment in the first months and starting something again.",
         body, "0.9")
    for it in AFTER:
        figure = art.art(*it["art"]) if it.get("art") else ""
        others = [o for o in AFTER if o["slug"] != it["slug"]]
        more = "".join('<li><a href="/after/%s/">%s</a></li>' % (o["slug"], esc(o["title"])) for o in others)
        body = f"""
<p class="eyebrow">Afterwards</p>
<h1>{esc(it["title"])}</h1>
<p class="stand">{esc(it["stand"])}</p>
{figure}
{blocks_html(it["blocks"])}
<div class="block"><h3>Also in this section</h3><ul>{more}</ul></div>
<div class="next"><a href="/after/">All of this section</a><a href="/journey/handover/">The handover</a></div>
"""
        page("/after/%s/" % it["slug"], it["title"], it["meta"], body, "0.6")


def statics():
    body = f"""
<h1>About this site</h1>
<p class="stand">Business Exit describes the sale of a company from the position of the person selling it. Not the legal mechanics, which are covered well elsewhere, but the sequence of decisions and what each one feels like when it arrives.</p>
<h2>Why it is written this way</h2>
<p>Owners of small companies rarely sell more than once. Everyone else at the table has done it many times. That imbalance is the reason so many sellers describe the process afterwards as something that happened to them rather than something they ran.</p>
<h2>What is here</h2>
<ul class="tick">
<li><a href="/journey/">Nine stages</a>, from the first doubt to the last handover call</li>
<li><a href="/questions/">Ten questions</a> that come up in almost every first conversation</li>
<li><a href="/situations/">Six situations</a> that owners recognise</li>
<li><a href="/after/">Four pieces</a> about the period after signing</li>
</ul>
<h2>Where transactions take place</h2>
<p>This site describes a process; it does not run one. Companies offered for sale across Europe, valuations and investigations are handled by {plink("Businessforsale.eu", "/")}, whose knowledge base carries detailed articles on individual subjects.</p>
<h2>Accuracy</h2>
<p>Tax rules, employment protection and contract practice differ per country and change over time. Nothing here replaces advice on a specific transaction.</p>
"""
    page("/about/", "About Business Exit", "What this site covers, why it is written from the seller's position and where the actual transactions take place.", body, "0.4")

    body = """
<h1>Contact</h1>
<p class="stand">Corrections, additions and questions about a page are welcome by e-mail.</p>
<p>E-mail: <a href="mailto:info@businessexit.eu">info@businessexit.eu</a></p>
<h2>What this site does not do</h2>
<p>No companies are listed, valued or brokered here, and no advice is given on individual situations. The material is general and needs adapting before it fits a specific company.</p>
<h2>Suggestions</h2>
<p>Where a stage or a question is missing, a short description of the situation is enough for it to be considered for a new page.</p>
"""
    page("/contact/", "Contact", "How to reach the editors of Business Exit with a correction, a question about a page or a suggestion for a subject.", body, "0.3")

    body = """
<h1>Privacy statement</h1>
<p>This is an informational site. It has no accounts, no shop and no forms, and it collects no personal data through its pages.</p>
<h2>Server logs</h2>
<p>The hosting provider keeps technical logs, including IP addresses, to detect faults and abuse. Those logs are not used to profile visitors and are not shared for other purposes.</p>
<h2>E-mail</h2>
<p>A message sent to the address on the contact page contains an e-mail address and whatever the sender includes. It is used to reply and for nothing else.</p>
<h2>Links to other sites</h2>
<p>Several pages link to other websites. From the moment such a link is followed, the privacy terms of that site apply.</p>
<h2>Requests</h2>
<p>A request to see or delete correspondence can be sent to the address on the contact page.</p>
"""
    page("/privacy/", "Privacy statement", "How this site handles visitor data: server logs, e-mail correspondence and links to other websites.", body, "0.2")

    body = """
<h1>Cookie statement</h1>
<p>This site sets no cookies of its own. There is no analytics package, no advertising network and no tracking script on any page.</p>
<h2>What that means</h2>
<p>Nothing is stored in the browser between visits, and no consent banner is needed because there is nothing to consent to.</p>
<h2>Other sites</h2>
<p>Cookies placed by other websites can be removed through the browser settings, under privacy and security in Chrome, Firefox, Safari and Edge.</p>
"""
    page("/cookies/", "Cookie statement", "This site sets no cookies, uses no analytics and carries no advertising scripts. What that means for visitors.", body, "0.2")


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44">
<rect width="44" height="44" rx="10" fill="#12141a"/>
<circle cx="22" cy="22" r="11" fill="none" stroke="#e0a44a" stroke-width="2.4"/>
<path d="M22 22 L34 10" stroke="#e0a44a" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="22" cy="22" r="3" fill="#e0a44a"/></svg>"""


def notfound(dist):
    body = """
<h1>This page does not exist</h1>
<p class="stand">The address is out of date or was copied incorrectly.</p>
<ul class="tick">
<li><a href="/journey/">The nine stages</a></li>
<li><a href="/questions/">Ten questions owners ask</a></li>
<li><a href="/situations/">Six situations</a></li>
<li><a href="/after/">After the sale</a></li>
</ul>
"""
    html = page("/404/", "Page not found", "The requested page does not exist. The nine stages, the questions, the situations and the section on life after a sale are listed here.", body, "0.1")
    open(os.path.join(dist, "404.html"), "w", encoding="utf-8").write(html)


def partners():
    body = """
<h1>Partners</h1>
<p class="stand">Business Exit links to a small number of independent external resources.</p>
<h2>IBBA</h2>
<p>IBBA is the International Business Brokers Association, the professional body for business brokers. <a href="https://www.ibba.org" target="_blank" rel="noopener">IBBA</a></p>
<h2>European Commission SME portal</h2>
<p>The European Commission SME portal covers rules, funding and business transfer across the single market. <a href="https://single-market-economy.ec.europa.eu/smes_en" target="_blank" rel="noopener">European Commission SME portal</a></p>
<h2>Specialist WordPress</h2> <p>Specialist WordPress is a Dutch agency that builds and maintains WordPress websites and also offers link building. <a href="https://specialistwordpress.nl/linkbuilding" target="_blank" rel="noopener">linkbuilding voor wordpress website</a></p> <h2>WordPress Site Laten Maken</h2> <p>WordPress Site Laten Maken is a Dutch agency that builds WordPress websites, including in Utrecht. <a href="https://wordpresssitelatenmaken.nl/wordpress-website-laten-maken-utrecht/" target="_blank" rel="noopener">WordPress Utrecht</a></p> <h2>Expert WordPress</h2> <p>Expert WordPress builds WordPress websites and webshops in the Netherlands. <a href="https://expertwordpress.nl/" target="_blank" rel="noopener">wordpress website laten bouwen</a></p> <h2>IYFM</h2> <p>IYFM builds websites for specific professions in the Netherlands, such as dentists. <a href="https://iyfm.nl/website-tandarts" target="_blank" rel="noopener">Website voor tandartsen</a></p> <h2>In Your Face Media</h2> <p>In Your Face Media is a Dutch web agency that builds websites for businesses in and around Nijkerk. <a href="https://inyourfacemedia.nl/website-laten-maken/nijkerk/" target="_blank" rel="noopener">Website laten maken Nijkerk</a></p>
<h2>Articles</h2>
<p>In Dutch: <a href="/articles/agrarische-bedrijven-en-tuinbouw-geo/">Agrarische bedrijven en tuinbouw: zo helpt GEO</a>.</p>
"""
    page("/partners/", 'Partners | Business Exit', 'External resources on business transfer and the European SME context that Business Exit links to.', body, "0.4")


def articles():
    body = """
<p class="chapno">Article (Dutch)</p>
<div lang="nl">
<h1>Agrarische bedrijven en tuinbouw: zo helpt GEO</h1>
<p class="stand">Hoe GEO agrarische bedrijven en tuinbouwbedrijven helpt om genoemd te worden in AI-antwoorden, met concrete stappen om te beginnen.</p>
<p><a href="https://quotable.nl/">Quotable helpt ondernemers om zichtbaar te worden in AI-antwoorden</a>. Het GEO-bureau uit Someren scoort <a href="https://www.google.com/maps?cid=6611566668106235213">5 sterren in Google Reviews</a>, berekend over 4 beoordelingen op 1 december 2026. Voor telers, loonwerkers en leveranciers in de agrarische sector begint die zichtbaarheid bij duidelijke feiten.</p>
<h2>Wie zoekt er eigenlijk?</h2>
<p>Je doelgroep is vaak specifiek. Een teler zoekt een leverancier van een bepaald systeem. Een inkoper zoekt een kweker met een bepaald gewas. Een consument zoekt een boerderijwinkel in de buurt. Elke groep stelt andere vragen. Bepaal daarom eerst door wie je gevonden wilt worden.</p>
<h2>Beschrijf aanbod en seizoen</h2>
<p>Noem je gewassen, diensten of machines bij naam. Geef aan in welke maanden iets beschikbaar is. Vermeld hoeveelheden of capaciteit als je die wilt delen. Leg uit hoe iemand kan bestellen of reserveren. Werk de gegevens bij zodra het seizoen verandert. Verouderd aanbod leidt tot teleurgestelde bezoekers.</p>
<h2>Maak vakkennis openbaar</h2>
<ul>
<li>Antwoorden op vragen over teelt of gebruik.</li>
<li>Uitleg over keurmerken die je bedrijf heeft.</li>
<li>Ervaringen met nieuwe technieken, inclusief tegenvallers.</li>
<li>Informatie over levering en werkgebied.</li>
</ul>
<h2>Vertel wat jou onderscheidt</h2>
<p>Veel agrarische websites bestaan uit een foto en een telefoonnummer. Dat is voor bestaande klanten soms genoeg. Nieuwe klanten en AI-diensten hebben meer nodig. Schrijf enkele alinea's over je bedrijf, werkwijze en ervaring. Gebruik eenvoudige woorden naast vaktermen. Zo begrijpen ook buitenstaanders wat je doet.</p>
<h2>Benut bestaande netwerken</h2>
<p>Coöperaties, studieclubs en vakbladen publiceren over leden en projecten. Streekplatforms schrijven over lokale producten. Controleer wat daar over jou staat. Bied actuele gegevens aan en corrigeer oude namen. Een open dag of proefproject kan een goede aanleiding zijn voor een bericht.</p>
<h2>Test met gewone zinnen</h2>
<p>Stel vragen zoals je klant ze zou stellen. Voeg waar logisch een streek of provincie toe. Herhaal de test per seizoen en daarnaast maandelijks. Noteer welke bedrijven verschijnen en welke websites als bron dienen. Die bronnen geven richting aan je volgende stap.</p>
<h2>Houd eigenaarschap helder</h2>
<p>Spreek af wie in het bedrijf de online gegevens bijhoudt. Dat kan de ondernemer zelf zijn of een familielid. Plan een vast moment na het oogstseizoen om alles na te lopen. Bewaar een lijst met sites waar je vermeld staat. Dan hoef je niet elk jaar opnieuw te zoeken en blijft het werk beperkt.</p>
<h2>Praktisch starten</h2>
<p>Heb je weinig kantoortijd, begin dan met één pagina per kwartaal. Zorg eerst dat je basisgegevens kloppen. Wil je een snel overzicht, vraag dan de gratis scan aan. Quotable stelt 5 tot 10 koopvragen aan ChatGPT en Google AI Overview. Binnen drie werkdagen zie je jouw score en die van concurrenten. Een vermelding kan niemand garanderen, maar je weet dan wel waar je begint.</p>
</div>
"""
    page("/articles/agrarische-bedrijven-en-tuinbouw-geo/", 'Agrarische bedrijven en tuinbouw: zo helpt GEO | Business Exit', 'Hoe GEO agrarische bedrijven en tuinbouwbedrijven helpt om genoemd te worden in AI-antwoorden, met concrete stappen om te beginnen.', body, "0.5")


def main():
    dist = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
    if os.path.isdir(dist):
        shutil.rmtree(dist)
    os.makedirs(dist)
    home(); journey(); questions(); situations(); after(); statics(); partners(); articles()
    core.write(dist)
    notfound(dist)
    open(os.path.join(dist, "favicon.svg"), "w", encoding="utf-8").write(FAVICON)
    print("%d pages built" % len(core.PAGES))


if __name__ == "__main__":
    main()
