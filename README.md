# Oniko Studio — V1.0

Atelier privat de montaj și animație 2D pentru AnimeRoTv. Prototip local-first: imaginile și audio sunt procesate în memoria browserului; aplicația nu trimite fișiere la vreun API. Nicio bibliotecă externă sau cheie API.

## Pornire privată de pe iPhone
1. În repository, Code → Codespaces → Create codespace on main.
2. Configurația pornește serverul local pe portul 8000. Dacă nu pornește, rulează în Terminal: python3 serve.py
3. În fila Ports, verifică Visibility = Private pentru 8000, apoi deschide adresa Forwarded Address în Safari. Nu selecta Public.
4. După utilizare, oprește Codespace din github.com/codespaces pentru a economisi cota gratuită. Verifică limitele de consum și nu activa consum plătit dacă vrei să rămâi la zero costuri.

Serverul oferă numai pagina editorului, nu fișierele repository-ului. Accesul privat la port este gestionat de GitHub, nu de un login propriu. Nu există un site public sau o găzduire permanentă.

## Utilizare
- Importă până la 30 de imagini; setează ordinea, durata, camera și textul fiecărei scene.
- Alege formatul vertical sau orizontal; activează zăpada și fade.
- Încarcă vocea și ambianța separat; setează volumele și poziția de început a vocii.
- Redă și exportă cu pagina deschisă. Exportul este în timp real și depinde de suportul browserului pentru Canvas captureStream, Web Audio și MediaRecorder. Preferă MP4, cu WebM ca alternativă.
- Salvează proiectul JSON local și importă-l ulterior. JSON include fișierele media; păstrează-l privat.

## Limite
V1 animează cadre statice cu mișcări de cameră și efecte. Nu este încă un generator video AI, editor video-to-video, motor Remotion sau lip-sync neuronal. Nu există stocare cloud pentru proiecte. Testarea pe iPhone real este necesară, inclusiv exportul; rezoluția 720p poate fi mai stabilă pe mobil.

## Dezvoltare locală
Python 3: python3 serve.py, apoi http://localhost:8000. Nu publica portul pe internet fără autentificare.

## Easy Studio (pagina principală)
Editor simplificat, optimizat pentru telefon. Scenă demo inclusă, decoruri și personaje pe straturi, preseturi de mișcare (deplasare, săritură, alunecare, dans), text, audio separat și export local. Pentru lip-sync aproximativ încarcă două PNG-uri transparente identice ca poziție, cu gura deschisă și închisă; schimbarea se face după intensitatea vocii, nu foneme. Editorul original rămâne la /advanced. Proiectele JSON Easy și Advanced au formate diferite. Nicio generare AI sau găzduire publică nu este activată.
