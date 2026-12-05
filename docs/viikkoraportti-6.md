Suurin osa ajasta on mennyt algoritmin tehon nostamiseen tasolta **n^2** kohti tasoa **n log n**.
Algoritmi on saanut vasta pienoisia parannuksia koska se, jota luulin ratkaisuksi olikin vain osa isompaa ongelmaa.
Lyhyesti sanottuna en ole saanut aikaan systeemiä joka tietää mistä aloittaa huonojen kolmioiden etsintä.
Toisin sanoen algoritmi ei toimi ollenkaan isommilla pisteiden määrällä. Esimerkiksi jo 3200 pistettä vaatii 17.3370 s aikaa
Käydessäni läpi Delaunayn implementointia löysin pari ratkaisua ongelmaan, mutta ne ovat joko jotain jota en täysin käsitä, valmiita ratkaisuja
tai avain toimen tapa.

Varmuuden vuoksi aloitin uuden edge-pohjaisen lähestymistavan.
Minusta tuntuu myös että projekti on siirtynyt luolaston kehittämisestä kohti Bowyer-Watson algoritmin hinkkausta. Luolaston/Kartan lopputuloksen luonne on jäänyt epäselväksi.

Hieman tarkemman tarkastelun jälkeen on selvää että koko tähän asti tehty työ on ollut enemmän tai vähemmän ajanhukkaa mikäli tavoitteena on n log n aikavaatimuksen algoritmi.
Tämä **ei** ole täsmälleen se mitä odotin kurssin välipalautuksilta joiden sisältö oli myönteinen mutta ne ehkä kuvastivat enemmän sitä, että jotakin oli tehty viikon aikana.

Algoritmin täydellisen uudelleenrakentamisen myötä myös kaikki aika joka on käytetty dokumentaatioon, testaukseen ja raportointiin on ollut enimmäkseen merkityksetöntä.
Kaiken muun lisäksi aikaisemmin käyttämäni Godot Delaunay moduuli on sekin aikavaatimukseltaan **n^2** ja toiminut ainoastaan pienellä skaalalla. 