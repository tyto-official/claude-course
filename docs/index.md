---
title: Claude i praktiken
hide:
  - navigation
---

<div class="course-hero" markdown="1">

<div class="course-hero__copy" markdown="1">

<p class="course-eyebrow">Grundkurs med Joel Thyberg</p>

# Claude i praktiken

Förstå hur en AI-agent arbetar, prova själv i Claude-appen och bygg ett projekt med samma underlag som i filmen.

<p class="course-facts">5 avsnitt · 49 minuter film</p>

[Börja med grunderna](#fran-modell-till-agent){ .md-button .md-button--primary }
[Hämta övningsfiler](#ovningsfiler){ .md-button }

</div>

<figure class="course-hero__art">
  <img src="assets/kitchen.webp" alt="En handritad kock vid arbetsbänken med en orderlapp, en receptbok och en ugn." width="760" height="580" fetchpriority="high">
  <figcaption>Bilden kommer från film 1, Från modell till agent.</figcaption>
</figure>

</div>

<div class="course-intro" markdown="1">

Se filmen, hämta underlaget och kopiera frågorna när du vill prova själv. Filmerna är på engelska med svensk undertext. Därför står frågorna på engelska även här. Lyserno, företaget i övningarna, är påhittat.

Du behöver ett Claude-konto för att följa med i appen. Samma fråga kan ge ett annat svar än i filmen. Använd kontrollpunkterna för att jämföra innehållet med underlaget.

</div>

<nav class="course-outline" aria-label="Kursens avsnitt">
  <a href="#fran-modell-till-agent"><span class="course-outline__number">01</span><span><strong>Från modell till agent</strong><small>Modellen, kontexten och verktygen · 10:13</small></span></a>
  <a href="#claude-och-copilot"><span class="course-outline__number">02</span><span><strong>Claude och Copilot</strong><small>Samma modell, olika förutsättningar · 9:12</small></span></a>
  <a href="#lar-kanna-claude-appen"><span class="course-outline__number">03</span><span><strong>Lär känna Claude-appen</strong><small>Din första chatt och ditt första dokument · 10:47</small></span></a>
  <a href="#arbeta-i-projekt"><span class="course-outline__number">04</span><span><strong>Arbeta i projekt</strong><small>Underlag, instruktioner och återkommande arbete · 12:33</small></span></a>
  <a href="#koppla-microsoft-365"><span class="course-outline__number">05</span><span><strong>Koppla Claude till Microsoft 365</strong><small>Sök efter och svara på ett testmejl · 5:54</small></span></a>
</nav>

## Från modell till agent { #fran-modell-till-agent }

<p class="course-section-label">Avsnitt 01 · Förstå grunderna</p>

<!-- video:film-01 -->

En språkmodell kan analysera och skriva text. För att läsa en fil, söka information eller skapa ett dokument behöver den ett system runt sig. I filmen använder vi ett kök som liknelse för hur delarna hänger ihop.

| Del | Vad den gör | Bilden från filmen |
| --- | --- | --- |
| Modell | Tolkar det du skickar och skapar ett svar. | Kocken |
| Instruktioner | Beskriver uppgiften och hur arbetet ska göras. | Husets regler och orderlappen |
| Kontext | Informationen modellen har framför sig i arbetet. | Arbetsbänken |
| Verktyg | Utför saker, till exempel läser filer eller söker på nätet. | Ugn och annan köksutrustning |
| Skills | Beskriver hur en viss typ av uppgift ska göras. | Receptpärmen |
| Minne | Sparar information som kan användas senare. | Anteckningsboken |

När modellen och systemet arbetar mot ett mål, utför steg och kontrollerar resultatet har vi det vi i kursen kallar en AI-agent.

### Fundera själv

Tänk dig att du vill jämföra tre offerter och få en tabell med priser och villkor.

1. Vilket underlag behöver Claude?
2. Vad ska den färdiga tabellen innehålla?
3. Hur kan du kontrollera att resultatet stämmer?

Du behöver inte öppna appen ännu. Försök beskriva uppgiften så att det går att avgöra när den är klar.

!!! tip "Ta med dig"
    Ett säkert formulerat svar kan innehålla fel. Kontrollera uppgifter som spelar roll mot underlaget. Instruktioner hjälper modellen att göra rätt, men ersätter inte behörigheter och kontroller.

## Claude och Copilot { #claude-och-copilot }

<p class="course-section-label">Avsnitt 02 · Skilj på modellen och appen</p>

<!-- video:film-02 -->

En modell och en app är olika saker. Anthropic utvecklar Claude-modellerna och appar som använder dem. Copilot är Microsofts namn på flera AI-produkter, där modeller ingår som en del av systemet.

Samma modell kan ge olika resultat i två appar. Instruktionerna, verktygen, behörigheterna och underlaget runt modellen påverkar vad den kan göra. I köksbilden är det samma kock i olika kök.

### Utgå från arbetsuppgiften

När du väljer var du ska göra en uppgift, kontrollera:

- Finns underlaget där, eller behöver du bifoga det?
- Kan appen skapa det resultat du vill ha, till exempel ett dokument eller ett kalkylark?
- Har du tillgång till de kopplingar och funktioner som behövs?
- Hur ska du granska resultatet?

Vilka funktioner du ser beror bland annat på konto, licens och organisationens inställningar.

### Fundera själv

Välj en återkommande uppgift från ditt arbete. Skriv ner vilket underlag som behövs och vilket resultat du vill få. Använd sedan frågorna ovan för att bedöma vilken app som passar uppgiften.

!!! tip "Ta med dig"
    Modellnamnet berättar inte allt. Se också vilket underlag och vilka verktyg appen faktiskt kan använda.

## Lär känna Claude-appen { #lar-kanna-claude-appen }

<p class="course-section-label">Avsnitt 03 · Skriv, följ upp och använd filer</p>

<!-- video:film-03 -->

Börja på [Claudes nedladdningssida](https://claude.com/download). Installera appen för din dator och logga in med det konto du ska använda. Har du ett konto genom jobbet följer du arbetsplatsens anvisningar.

I filmen tittar vi på modellval, filuppladdning, historik och inställningar. Namn och placeringar kan ändras när appen uppdateras.

### Skriv din första fråga

<p class="course-time">3:16 i filmen</p>

Starta en ny chatt och be om ett kort mejlutkast:

```text
Draft a short email inviting the team to a meeting about Lyserno's showroom deliveries. Leave the date and time blank.
```

Klicka på **Edit** vid din första fråga och lägg till den här meningen sist. Skicka frågan igen.

```text
Sign the email with my name, Joel.
```

Fortsätt sedan med en ny fråga i samma chatt:

```text
Make it shorter and friendlier. Keep the date and time blank.
```

Kontrollera att mejlet blev kortare, att datum och tid fortfarande är tomma och att namnet står kvar.

### Prova diktering och röstläge

<p class="course-time">5:06 i filmen</p>

Klicka på mikrofonen och säg det här. Claude skriver in orden i chattrutan så att du kan läsa dem innan du skickar.

```text
Write a short note to my team. Say they did a good job.
```

Öppna sedan röstläget och prova samma fråga som i filmen:

```text
How can I start a team meeting?
```

### Sammanfatta en rapport

<p class="course-time">6:05 i filmen</p>

[Hämta kvartalsrapporten för Q3 2026](downloads/film-03/kvartalsrapport-q3-2026.pdf){ .md-button download="kvartalsrapport-q3-2026.pdf" }

1. Starta en ny chatt och bifoga rapporten med plusknappen.
2. Be Claude sammanfatta den:

    ```text
    Summarise this Swedish report in English in five short bullet points for a colleague who missed the meeting.
    ```

3. Kontrollera siffrorna i svaret mot rapporten. Titta särskilt på antal kollin och andelen leveranser i tid.
4. Be om ett dokument som går att dela:

    ```text
    Turn this summary into an editable one-page document titled 'Lyserno Q3 Brief'.
    ```

Öppna resultatet och prova att redigera eller ladda ner det om funktionen finns på ditt konto.

??? note "Kontrollpunkter för övningsrapporten"
    På sidan 3 står det att Lyserno skickade 2 490 kollin, varav 2 422 kom i tid. Det är 97,3 procent, under målet på 98 procent. September stod för 36 av kvartalets 68 sena leveranser. Kontrollera också att Claude inte påstår sig veta något som rapporten inte säger.

!!! tip "Ta med dig"
    Fortsätt i samma chatt när du förbättrar samma uppgift. Börja gärna en ny chatt när du byter ämne.

## Arbeta i projekt { #arbeta-i-projekt }

<p class="course-section-label">Avsnitt 04 · Samla återkommande arbete</p>

<!-- video:film-04 -->

En chatt passar för en avgränsad fråga. Ett projekt passar när flera uppgifter hör ihop eller när du vill komma tillbaka till samma arbete med gemensamt underlag och instruktioner.

Filmen visar projektvyn med ett huvudsamtal och trådar. Huvudsamtalet kan lämna större uppgifter till trådar som arbetar med dem och rapporterar tillbaka. Funktionen kan se annorlunda ut eller saknas på ditt konto. [Läs om tillgång och projekt hos Anthropic](https://code.claude.com/docs/en/claude-projects).

### Förbered underlaget

[Hämta startmappen med kvartalsrapporter](downloads/film-04/kvartalsrapporter-start.zip){ .md-button .md-button--primary download="kvartalsrapporter-start.zip" }

Packa upp zip-filen. Mappen `Kvartalsrapporter` innehåller tre PDF:er i undermapparna `Q2` och `Q3`. Om du vill hämta dem en och en finns de under [övningsfiler](#ovningsfiler). Rapporten för Q3 2026 lägger du till senare, precis som i filmen.

### Skapa projektet

<p class="course-time">3:44 i filmen</p>

1. Öppna **Projects** och klicka på **New project**.
2. Ge projektet namnet `Lyserno - Quarterly Delivery Review`.
3. Beskriv arbetet:

    ```text
    Prepare our showroom delivery review for each quarterly operations meeting.
    ```

4. Välj **Context → + → Upload folder**, välj den uppackade mappen `Kvartalsrapporter` och klicka på **Create project**.
5. Öppna projektets inställningar via kugghjulet. Lägg in följande under **Memory → Project instructions** och spara:

    ```text
    Keep the quarterly slide decks visually consistent. Use the same colours, fonts and layout as the previous deck when one is available.
    ```

### Gör genomgången för Q2

<p class="course-time">6:56 i filmen</p>

Skriv i projektets huvudsamtal:

```text
Prepare a five-slide deck for our Q2 operations meeting. Compare Q2 2026 with Q2 2025. Cover the headline result, shipment volume, monthly on-time delivery against the 98% target, reasons for delays, and two questions for the team to discuss.
```

Följ arbetet i tråden om projektvyn har den funktionen. När presentationen är klar kontrollerar du siffrorna mot rapporterna och granskar att bilderna går att läsa.

Öppna sedan tråden under **Threads** och prova att ändra den första diskussionsfrågan på bild 5:

```text
The carrier will join our meeting. On slide 5, replace the first discussion question with: "Did our pickup schedule match the busiest days in June?"
```

### Kom tillbaka nästa kvartal

<p class="course-time">9:58 i filmen</p>

[Hämta rapporten för Q3 2026](downloads/film-03/kvartalsrapport-q3-2026.pdf){ .md-button download="kvartalsrapport-q3-2026.pdf" }

Lägg till rapporten i mappen `Q3` i projektets **Context**. Be sedan om nästa presentation i huvudsamtalet:

```text
The Q3 report is now in. Create a new five-slide deck for our Q3 operations meeting. Compare Q3 2026 with Q3 2025.
```

Jämför presentationerna. Följde Claude instruktionen om färger, typsnitt och upplägg? Kontrollera sedan slutsatsen över båda kvartalen:

```text
Looking at both presentations, how did our delivery performance change from Q2 to Q3 in 2026? Give me one takeaway for the next operations meeting.
```

??? note "Kontrollpunkter för kvartalsrapporterna"
    | Kvartal | Kollin | Leveranser i tid | Sena kollin |
    | --- | ---: | ---: | ---: |
    | Q2 2025 | 2 150 | 96,4 % | 78 |
    | Q2 2026 | 2 340 | 97,9 % | 48 |
    | Q3 2025 | 2 310 | 96,3 % | 86 |
    | Q3 2026 | 2 490 | 97,3 % | 68 |

    Mellan Q2 och Q3 2026 ökade volymen från 2 340 till 2 490 kollin, medan andelen i tid sjönk från 97,9 till 97,3 procent. Båda kvartalen låg under målet på 98 procent. Har Claude angett en orsak till en enskild månads förseningar? Se efter om rapporten faktiskt delar upp orsakerna per månad.

!!! tip "Ta med dig"
    Lägg gemensamt underlag och återkommande instruktioner i projektet. Kontrollera varje nytt resultat även när tidigare uppgifter blev rätt.

## Koppla Claude till Microsoft 365 { #koppla-microsoft-365 }

<p class="course-section-label">Avsnitt 05 · Connectors och Outlook</p>

<!-- video:film-05 -->

Med en connector kan Claude till exempel leta upp mejl i Outlook. I filmen kopplar vi Microsoft 365, letar upp ett mejl och svarar i samma tråd. För att göra exakt som i filmen behöver du ett testkonto där kopplingen och verktyget för att skicka mejl är tillåtna. [Läs om Microsoft 365-kopplingen hos Anthropic](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365).

### Förbered testmejlet

<p class="course-time">1:51 i filmen</p>

[Hämta exempelmejlet ”Faulty product”](downloads/film-05/faulty-product.txt){ .md-button download="faulty-product.txt" }

1. Skicka övningsmejlet till en Outlook-inkorg du använder för test. Använd ämnesraden `Faulty product` och se till att mejlet kom in i dag, eftersom frågan i filmen söker på dagens mejl.
2. Följ filmen via **Plugins → Connectors → Show all → Microsoft 365**. Välj **Add** och logga in med testkontot. Om kopplingen är spärrad kan du göra övningen utan Outlook längre ner.

### Hitta mejlet och svara

<p class="course-time">3:44 i filmen</p>

Starta en ny chatt. Kopiera frågan från filmen:

```text
What emails did I get in Outlook today? Give me a quick summary and flag anything that needs a reply.
```

Kontrollera att Claude hittar `Faulty product` och att svaret gäller lampan som har slutat fungera. Om du vill följa även sändningssteget i filmen, kontrollera först att både avsändare och mottagare är dina testkonton. Den här frågan kan skicka ett riktigt mejl:

```text
Reply to that email. Keep it short and say we'll look into it today and get back to them by noon tomorrow.
```

Öppna **Skickat** i Outlook och kontrollera att svaret ligger i samma tråd. Om du hellre granskar ett utkast, använd frågan nedan i stället.

### Prova utan att skicka något

Öppna en ny chatt och bifoga exempelmejlet. Uppgiften går att göra även utan en Outlook-koppling.

```text
Summarise the attached email and tell me if it needs a reply. Draft a short reply saying we'll look into it today and get back by noon tomorrow. Do not send anything.
```

## Övningsfiler { #ovningsfiler }

Här är underlaget samlat. Välj startpaketet om du vill ha mappstrukturen från projektfilmen. Alla rapporter går också att hämta som enskilda PDF:er.

| Fil | Användning |
| --- | --- |
| [Kvartalsrapporter, startmapp, ZIP](downloads/film-04/kvartalsrapporter-start.zip) | Packa upp och använd när du skapar projektet i avsnitt 4. |
| [Kvartalsrapport Q2 2025, PDF](downloads/film-04/kvartalsrapport-q2-2025.pdf) | Jämförelseunderlag för Q2. Ingår i startmappen. |
| [Kvartalsrapport Q2 2026, PDF](downloads/film-04/kvartalsrapport-q2-2026.pdf) | Underlag för Q2-presentationen. Ingår i startmappen. |
| [Kvartalsrapport Q3 2025, PDF](downloads/film-04/kvartalsrapport-q3-2025.pdf) | Jämförelseunderlag för Q3. Ingår i startmappen. |
| [Kvartalsrapport Q3 2026, PDF](downloads/film-03/kvartalsrapport-q3-2026.pdf) | Rapporten du sammanfattar i avsnitt 3. Lägg till den separat under projektövningen i avsnitt 4. |
| [Testmejl ”Faulty product”, TXT](downloads/film-05/faulty-product.txt) | Använd i Outlook-övningen eller bifoga i en chatt i avsnitt 5. |

<div class="course-closing" markdown="1">

### Prova med en egen uppgift

Välj något litet från ditt arbete. Beskriv målet, lägg till det underlag du får använda och bestäm hur du ska kontrollera resultatet. Förbättra sedan svaret i samtalet.

[Tillbaka till kursstarten](#claude-i-praktiken)

</div>
