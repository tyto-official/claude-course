---
title: Claude i praktiken
hide:
  - navigation
---

<div class="course-hero" markdown="1">

<p class="course-eyebrow">TyTo · Grundutbildning med Joel Thyberg</p>

# Claude i praktiken

Förstå grunderna, hitta i appen och prova med eget underlag. Här finns filmerna, instruktionerna och filerna du behöver för att följa med.

<div class="course-facts"><span>4 avsnitt</span><span>43 minuter film</span><span>Öva i egen takt</span></div>

[Börja med grunderna](#fran-modell-till-agent){ .md-button .md-button--primary }
[Hämta övningsfiler](#ovningsfiler){ .md-button }

</div>

<div class="course-intro" markdown="1">

Se ett avsnitt och prova sedan själv. Du behöver inga förkunskaper om AI. För de praktiska övningarna behöver du ett Claude-konto och tillgång till funktionerna som används i filmen. Lyserno, företaget i övningarna, är påhittat.

Filmerna publiceras här när de finns på YouTube. Du kan redan nu läsa avsnitten och använda övningsmaterialet.

</div>

<nav class="course-outline" aria-label="Kursens avsnitt">
  <a href="#fran-modell-till-agent"><span class="course-outline__number">01</span><span><strong>Från modell till agent</strong><small>Modellen, kontexten och verktygen · 10:13</small></span></a>
  <a href="#claude-och-copilot"><span class="course-outline__number">02</span><span><strong>Claude och Copilot</strong><small>Samma modell, olika förutsättningar · 9:12</small></span></a>
  <a href="#lar-kanna-claude-appen"><span class="course-outline__number">03</span><span><strong>Lär känna Claude-appen</strong><small>Din första chatt och ditt första dokument · 10:47</small></span></a>
  <a href="#arbeta-i-projekt"><span class="course-outline__number">04</span><span><strong>Arbeta i projekt</strong><small>Underlag, instruktioner och återkommande arbete · 12:33</small></span></a>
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

Starta en ny chatt och be om ett kort mejlutkast:

```text
Write a short email inviting my team to a meeting about deliveries
to Lyserno's showrooms. Leave the date and time blank.
```

Fortsätt i samma chatt:

```text
Make it shorter and friendlier. Keep the date and time blank.
```

Lägg till ditt namn eller ändra tonen. Lägg märke till att du kan styra vidare i samtalet utan att skriva om hela uppgiften.

### Sammanfatta en rapport

[Hämta kvartalsrapporten för Q3 2026](downloads/film-03/kvartalsrapport-q3-2026.pdf){ .md-button download="kvartalsrapport-q3-2026.pdf" }

1. Starta en ny chatt och bifoga rapporten med plusknappen.
2. Be Claude sammanfatta den:

    ```text
    Summarise the attached report in English in five short bullet points
    for a colleague who missed the meeting. Use only the report.
    ```

3. Kontrollera siffrorna i svaret mot rapporten. Titta särskilt på antal kollin och andelen leveranser i tid.
4. Be om ett dokument som går att dela:

    ```text
    Turn this summary into a one-page document called Lyserno Q3 Brief.
    Keep the key figures and make the next steps easy to find.
    ```

Öppna resultatet och prova att redigera eller ladda ner det om funktionen finns på ditt konto.

??? note "Kontrollpunkter för övningsrapporten"
    Rapporten för Q3 2026 anger 2 490 kollin och 97,3 procent leveranser i tid. Jämför även ordval och slutsatser med rapporten. Ett svar kan ha rätt totalsiffror men ändå dra en slutsats som underlaget inte stödjer.

!!! tip "Ta med dig"
    Fortsätt i samma chatt när du förbättrar samma uppgift. Börja gärna en ny chatt när du byter ämne.

## Arbeta i projekt { #arbeta-i-projekt }

<p class="course-section-label">Avsnitt 04 · Samla återkommande arbete</p>

<!-- video:film-04 -->

En chatt passar för en avgränsad fråga. Ett projekt passar när flera uppgifter hör ihop eller när du vill komma tillbaka till samma arbete med gemensamt underlag och instruktioner.

Filmen visar projektvyn med ett huvudsamtal och trådar. Huvudsamtalet kan lämna större uppgifter till trådar som arbetar med dem och rapporterar tillbaka. Funktionen kan se annorlunda ut eller saknas på ditt konto. [Läs om tillgång och projekt hos Anthropic](https://code.claude.com/docs/en/claude-projects).

### Förbered underlaget

[Hämta startmappen med kvartalsrapporter](downloads/film-04/kvartalsrapporter-start.zip){ .md-button .md-button--primary download="kvartalsrapporter-start.zip" }
[Hämta nästa rapport: Q3 2026](downloads/film-03/kvartalsrapport-q3-2026.pdf){ .md-button download="kvartalsrapport-q3-2026.pdf" }

Packa upp zip-filen på datorn. Mappen `Kvartalsrapporter` innehåller rapporterna för Q2 2025, Q2 2026 och Q3 2025. Vänta med Q3 2026 tills det är dags att lägga till nästa kvartal.

### Skapa projektet

1. Öppna Projects och välj att skapa ett nytt projekt.
2. Ge det namnet `Lyserno – Quarterly Delivery Review`.
3. Beskriv arbetet:

    ```text
    Prepare our showroom delivery review for each quarterly operations meeting.
    ```

4. Lägg till den uppackade mappen `Kvartalsrapporter` som underlag.
5. Lägg till en projektinstruktion:

    ```text
    Keep the quarterly slide decks visually consistent.
    Use the same colours, fonts and layout as the previous deck
    when one is available.
    ```

### Gör genomgången för Q2

Skriv i projektets huvudsamtal:

```text
Prepare a five-slide deck for our Q2 operations meeting.
Compare Q2 2026 with Q2 2025. Cover the headline result, shipment volume,
monthly on-time delivery against the 98% target, reasons for delays,
and two questions for the team to discuss.
```

Följ arbetet i tråden om projektvyn har den funktionen. När presentationen är klar kontrollerar du siffrorna mot rapporterna och granskar att bilderna går att läsa.

Prova att ändra en av diskussionsfrågorna direkt i tråden:

```text
The carrier will join our meeting. On slide 5, replace the first discussion
question with: "Did our pickup schedule match the busiest days in June?"
```

### Kom tillbaka nästa kvartal

Lägg till rapporten för Q3 2026 i projektets underlag. Be sedan om nästa presentation:

```text
The Q3 report is now in. Create a new five-slide deck for our Q3 operations
meeting. Compare Q3 2026 with Q3 2025.
```

Jämför presentationerna. Följde Claude instruktionen om färger, typsnitt och upplägg? Kontrollera sedan slutsatsen över båda kvartalen:

```text
Looking at both presentations, how did our delivery performance change
from Q2 to Q3 in 2026? Give me one takeaway for the next operations meeting.
```

??? note "Kontrollpunkter för kvartalsrapporterna"
    | Kvartal | Kollin | Leveranser i tid | Sena kollin |
    | --- | ---: | ---: | ---: |
    | Q2 2025 | 2 150 | 96,4 % | 78 |
    | Q2 2026 | 2 340 | 97,9 % | 48 |
    | Q3 2025 | 2 310 | 96,3 % | 86 |
    | Q3 2026 | 2 490 | 97,3 % | 68 |

    Målet i övningen är 98 procent leveranser i tid. Procentsiffrorna i rapporterna är avrundade.

!!! tip "Ta med dig"
    Lägg gemensamt underlag och återkommande instruktioner i projektet. Kontrollera varje nytt resultat även när tidigare uppgifter blev rätt.

## Övningsfiler { #ovningsfiler }

Alla filer nedan hör till det påhittade företaget Lyserno. Samma rapport för Q3 2026 används i både avsnitt 3 och 4.

| Fil | Användning |
| --- | --- |
| [Kvartalsrapport Q3 2026, PDF](downloads/film-03/kvartalsrapport-q3-2026.pdf) | Sammanfatta rapporten i avsnitt 3. Lägg till den som nytt underlag i avsnitt 4. |
| [Kvartalsrapporter, startmapp, ZIP](downloads/film-04/kvartalsrapporter-start.zip) | Packa upp och använd när du skapar projektet i avsnitt 4. |

<div class="course-closing" markdown="1">

### Prova med en egen uppgift

Välj något litet från ditt arbete. Beskriv målet, lägg till det underlag du får använda och bestäm hur du ska kontrollera resultatet. Förbättra sedan svaret i samtalet.

[Tillbaka till kursstarten](#claude-i-praktiken)

</div>
