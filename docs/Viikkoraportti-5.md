# Viikkoraportti 5

Tämän viikon aikaansaannokset ovat jääneet vähemmälle. Olen matemaattisesti selvillä miten Delaunauy triangulaatio muutetaan Voronoi-diagrammiksi mutta toteutus jää puuttumaan.
Lisäksi on paljastunut ns. rampauttava heikkous, jossa on mahdollista että tulkitsin väärin miten tekoälyä saa hyödyntää koodin tuottamisessa. Asia menee semantiikaksi, mutta tulkitsin että "kaiken koodin täytyy olla itse kirjoitettua" viittasi yksinomaan siihen että kaiken koodin täytyy olla itse tuotettua eikä muualta lainattua. Olen käyttänyt tekoälyä bugikorjauksiin ja jopa testin:
**circumcircle_test_visual.plot_circumcircle** kirjoittamiseen. Noh, seuraavalla kerralla otan neuvosta vaarin ja yksinkertaisesti porttaan yhden Godot-kirjastoistani käsin.

KonkoMeshin kanssa työskentelyssä on tullut vastaan ikävä snägi. Kolmion orientaatiota ei ole varmistettu varhaisessa vaiheessa ja lopputuloksena saman kolmion orientaatio tarkistetaan lukemattomia kertoja
bowyer-watson.py moduulissa. Yksittäisten kolmioiden tai pisteiden poistaminen on myös äärimmäisen ongelmallista.
