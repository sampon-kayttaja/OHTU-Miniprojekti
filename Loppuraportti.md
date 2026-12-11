# Loppuraportti

Tämä teksti on loppuraportti ryhmältä "_BibTex-viite sovellus_", johon kuuluvat Beda Mäkinen, Matias Tamminen ja Sampo Toijonen. Ryhmä oli niin sanottu sairastaneiden ryhmä, eli aloitimme työt viikkoa myöhemmin muihin ryhmiin nähden, ja meillä oli vain kolme sprinttiä.

## Ensimmäinen sprintti

Ensimmäisen sprintin aikana suurin haaste oli se, että eri ryhmäläiset ottivat itselleen taskeja ristiin eri user storyistä, jolloin syntyi paljon tilanteita, joissa yhden kehittäjän työ joutui odottamaan toisen kehittäjän työn valmistumista. Tästä aiheutui hukkaa. Osittain tästä syystä kaikki ensimmäiseen sprinttiin valitut user storyt valmistuivat vasta katselmointia edeltävänä iltana. Asia otettiin esille ensimmäisessä retrospektiivissä ja korjaantui toiseen sprinttiin.

Ensimmäisessä sprintissä oli myös uhka siitä, että työskentely klusterilla olisi voinut viivästyä, koska ainoastaan yksi ryhmäläinen päätyi ottamaan heti alusta alkaen selvää, miten tuotantoon vienti OKD-klusterille tapahtui. Uhka ei kuitenkaan realisoitunut, koska kaikki hoitivat oman osuutensa sovitusti. Tämäkin asia otettiin esille retrospektiivissä, ja heti retrospektiivin jälkeen ryhmä katsoin yhdessä, miten klusteria käytetään.

Lisäksi yhden ryhmäläisen paikallinen sovellus ei toiminut oikein tietokannan kanssa, koska flask oli käynnistetty väärin parametrein. Ongelma korjaantui sprintin lopussa kun ryhmä keksi, mistä virhe johtui.

Ensimmäisessä sprintissä myös työnjako oli hieman epätasainen. Tämä ei johtunut kenestäkään yksittäisestä henkilöstä vaan vain ajautui siihen tilaan. Ongelma korjaantui seuraaviin sprintteihin.

## Toinen sprintti

Toisessa sprintissä suurin haaste oli ryhmäläisten sairastelu, joka johti siihen, että ryhmä ei päätynyt tapaamaan sprintin aikana kasvokkain kertaakaan. Tästä huolimatta kommunikaatio toimi yllättävänkin hyvin, ja kaikki storyt saatiin tehdyksi.

Toinen haaste oli siinä, että vaikka työtä kyllä tehtiin tasaisesti ja hyvin, backlogeilla olevat user storyt ja taskit eivät aina olleet claimattuina ja ajan tasalla statuksen suhteen. Asia otettiin esiin toisessa retrospektiivissä. Ongelma ei täysin korjaantunut kolmanteen sprinttiin, mutta selkeää parantumista asian suhteen kuitenkin tapahtui.

Toisen sprintin aikana koodin sisäinen laatu alkoi heiketä etenkin toisteisuuden osalta. Katsoimme kuitenkin kokonaisaikataulua ja totesimme, että kolmen sprintin projektissa teknisen velan maksupäivä ei tule vastaan ja jätimme asian suuremmatta huomiotta.

## Kolmas sprintti

Kolmannen sprintin haasteena oli se, että yksi ryhmäläinen oli (hyväksyttävistä syistä) estynyt osallistumasta loppudemoon. Demo meni kuitenkin varsin hyvin kahdellakin jäsenellä. Lisäksi haasteena oli se, että loppudemo tuli suhteessa paljon aikaisemmin vastaan kuin muilla ryhmillä, joten sprintin aikainen työ oli tehtävä jokseenkin etupainoisesti.

Yksi tekninen haaste oli yksikkötestauskattavuuden raportointi. Ryhmä yritti ensin linkittää coverage-työkalun html-raporttia lisäämällä whitelistin .gitignore-tiedostoon. Lopputulos ei kuitenkaan ollut hyvä, joten päädyimme lopulta käyttämään Codecovia.

Sisäisen laadun ongelmat jatkuivat, mutta tyydyimme vain kirjaamaan havainnot retrospektiiviraporttiin.

## Mikä meni hyvin, mitä pitäisi parantaa

Kaiken kaikkiaan ryhmätyöskentely sujui erinomaisesti. Yllä kuvatut ongelmat kumpuavat lähinnä hyvin ongelmakeskeisestä loppuraportin tehtävänannosta. Kaikki ryhmäläiset olivat hyvin saavutettavissa koko projektin ajan, eikä kukaan jättänyt esimerkiksi vastaamatta viesteihin. Tämä oli erityisen tärkeää sairastapausten aikana.

Ryhmän sisällä vallitsi psykologinen turvallisuus. Ongelmia uskallettiin ottaa avoimesti esiin muita syyllistämättä.

Seuraavalla kerralla ehkä teknistä velkaa ei ole syytä päästää kasvamaan niin paljon kuin tässä projektissa. Projektin erityislaatuinen aikataulu kuitenkin päästi meidät pälkähästä asian suhteen.

Ryhmä koki, että Tietokannat ja web-ohjelmointi -kurssin tiedoista oli suurta apua projektin teossa, erityisesti flask-kirjaston käytön kanssa.

## Asiat, joita opimme

Projekti oli kunkin ryhmäläisen ensimmäinen kokemus ohjelmistokehityksestä osana tiimiä. Opimme Scrumin perusteet käytännön työn kautta. Myös ryhmätyöskentelytaidot harjaantuivat.

Teknisellä tasolla CI/CD-putken asentaminen oli positiivinen kokemus. Automaattinen yksikkö- ja robot-testaus toimi heti oikein. Myös Pylintin ja Codecovin asentaminen onnistui hyvin. Meillä oli jopa yhteinen precommit hook Pylintille.

## Asiat, joita olisimme halunneet oppia

Olisimme ehkä kaivanneet hieman aidompaa asiakasrajapinnassa toimimisen simulaatiota. Sprinttien katselmoinneissa "roolileikki" jäi hyvin taka-alalle.

Teimme alussa periaatepäätöksen, että toteutamme trunk based developmentia. Olisi ehkä ollut hyödyllistä oppia myös muita lähestymistapoja versionhallinnan brancheihin.

## Mikä tuntui turhalta

GitHubin Projects-toiminnallisuus tuntui hyvin turhauttavalta. Project- ja sprint-backlogien hallinnointi oli hyvin kömpelöä. Itse backlogien hallinnointi ja burnup-kaavioiden tuottaminen oli sinänsä tärkeää, mutta toteutus oli todella huono.

Scrumin viitekehys tuntui aika jäykältä. Olisimme ehkä pitäneet enemmän Kanban-tyylisestä menetelmästä, jossa seuraava user story siirtyy työn alle edellisen valmistuttua, irrallaan sprinttirakenteesta.
