# Oniko Studio — Easy & Advanced

Editor 2D pentru AnimeRoTv. Site public dacă GitHub Pages este activat. Fișierele importate sunt procesate local în browser, nu sunt încărcate automat. Nu există autentificare în editorul public; nu introduce secrete în repository.

## GitHub Pages
În Settings → Pages, selectează Deploy from a branch, main, / (root), apoi Save. Pagina principală este index.html, iar advanced.html este editorul avansat. Nu este necesar un server sau Codespaces pentru Pages.

## Utilizare
- Importă decoruri, personaje PNG transparente, voce și muzică.
- Selectează scene, durată, preseturi de mișcare, cameră, zăpadă și text.
- Pentru lip-sync aproximativ încarcă două PNG-uri aliniate, cu gura deschisă și închisă. Comutarea se face în funcție de intensitatea vocii.
- Exportă video în timp real, cu pagina deschisă. MP4 dacă browserul îl suportă, altfel WebM. Rezoluția 720p poate fi mai stabilă pe mobil.
- Salvează proiectele JSON local; acestea includ materialele media. Nu le distribui dacă sunt private.
- Editorul avansat rămâne disponibil prin linkul din antet; formatele JSON diferă.

## Limite
Nu este un generator video AI, motor Remotion sau lip-sync neuronal. Nu există stocare cloud pentru proiecte. Exportul necesită testare pe dispozitiv real.

## Dezvoltare locală
Python 3: python3 serve.py, apoi http://localhost:8000. Dacă folosești Codespaces, păstrează portul 8000 privat și oprește instanța când ai terminat.
