
Currency CLI


I dette projekt har jeg lavet et simpelt CLI‑program i Python, som kan omregne valuta ved hjælp af en API.

Programmet køres fra terminalen, hvor man skriver en fra‑valuta, en til‑valuta og et beløb. Programmet sender derefter en forespørgsel til API’et og returnerer den aktuelle omregning i terminalen.

Jeg har brugt argparse til at håndtere input fra command line. Det betyder, at programmet kan modtage argumenter direkte, når det startes. Jeg har også lavet det sådan, at man kan give sin API‑nøgle enten via --key i terminalen eller ved at gemme den i en .env fil. Til det har jeg brugt python-dotenv.

Derudover har jeg brugt requests til at sende en HTTP GET request til API’et og modtage data i JSON-format.

Projektet er sat op med et virtual environment (venv), så afhængighederne kun er installeret lokalt i projektet og ikke globalt på computeren.

