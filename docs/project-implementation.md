<!-- Toteutusdokumentin tulee sisältää seuraavat:

    Ohjelman yleisrakenne
    Saavutetut aika- ja tilavaativuudet (esim. O-analyysit pseudokoodista)
    Suorituskyky- ja O-analyysivertailu (mikäli sopii työn aiheeseen)
    Työn mahdolliset puutteet ja parannusehdotukset
    Laajojen kielimallien (ChatGPT yms.) käyttö. Mainitse mitä mallia on käytetty ja miten. Mainitse myös mikäli et ole käyttänyt. Tämä on tärkeää!
    Lähteet, joita olet käyttänyt, vain ne joilla oli merkitystä työn kannalta. -->

TODO: Käännä englanniksi ja puhtaaksikirjoita

## Ohjelman yleisrakenne

Pääohjelma saa syötteeksi tai sen avulla valitaan joukko pisteitä.

- Triangulate.py toimii kantavana voimana ja sisältää raskaan trigonometrisen sisällön
- KonkoMesh on taustalla oleva tietorakenne
- bowyer_watson.py rakentuu näiden päälle ja suorittaa kolmioinnin

-Pääohjelma
|
|
|-Bowyer-Watson algoritmi---------------------\
|
|-Bowyer-Watsonin tulos Voronoi-muuttajaan-----|-- Visualisoija
|
|-MST muodostaminen (Prim tai Kruskal)-------/

## Laajojen kielimallien käyttö
- Dokumentaation muotoilussa, varsinkin aika- ja tilavaatimuksien osalta (tarkistuksen mukaan täsmää wikipedian kanssa, testeistä lisää myöhemmin)
- suunnittelussa ja tiedonhaussa 
- gpt-6-luna mallia käyetetty roadmapissa
- bugien metsästyksessä
- agenttisia ominaisuuksia EI ole käytetty koko työn tekemiseen 

## Testausvaihe
- matplotlib tai vastaavaa välittömän visualisaation käyttöön ottamiseen oman käyttöliittymän puuttuessa
- MATLAB lisenssi ja sen delaunay-algoritmi verrokkina ja luotettavana lopputuloksen tarkistajana

## Testilaajennukset
- Testauksessa käytetään paljon visuaalista esitystä joka vaatii nykyisellään moduulien manuaalista ajoa
- Matlabin python-moduuli käyttöön testien sisällä
- Oman algoritmin ja matlabin delaunay-algoritmin suorituskyvyn ja jalanjälkien vertailu

## Lähteet
- Kaiva sen kirjan nimi Helkasta
- Wikipedia delaunay, watson etc.
- https://ianthehenry.com/posts/delaunay/ <-- lisää waybackmachine
- https://people.csail.mit.edu/indyk/6.838-old/handouts/lec9.pdf
- Circumcenter: https://ics.uci.edu/~eppstein/junkyard/circumcenter.html
- Guibas & Stolfi https://dl.acm.org/doi/epdf/10.1145/282918.282923
- General and Sweepline Algorithm https://people.eecs.berkeley.edu/~jrs/papers/triangle.pdf
- Shewcuck's error bound check https://people.eecs.berkeley.edu/~jrs/meshpapers/robnotes.pdf