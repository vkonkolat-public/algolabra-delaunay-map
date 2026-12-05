Suurin osa ajasta on mennyt algoritmin tehon nostamiseen tasolta **n^2** kohti tasoa **n log n**.
Algoritmi on saanut vasta pienoisia parannuksia koska se, jota luulin ratkaisuksi olikin vain osa isompaa ongelmaa.
Lyhyesti sanottuna en ole saanut aikaan systeemiä joka tietää mistä aloittaa huonojen kolmioiden etsintä.
Toisin sanoen algoritmi ei toimi ollenkaan isommilla pisteiden määrällä. Esimerkiksi jo 3200 pistettä vaatii 17.3370 s aikaa
Käydessäni läpi Delaunayn implementointia löysin pari ratkaisua ongelmaan, mutta ne ovat joko jotain jota en täysin käsitä, valmiita ratkaisuja

Varmuuden vuoksi aloitin uuden edge-pohjaisen lähestymistavan.
Minusta tuntuu myös että projekti on siirtynyt luolaston kehittämisestä kohti Bowyer-Watson algoritmin hinkkausta. Luolaston/Kartan lopputuloksen luonne on jäänyt epäselväksi.