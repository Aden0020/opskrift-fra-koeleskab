# 🥘 Opskrift fra køleskabet

Eksamensprojekt. En applikation der foreslår opskrifter ud fra de ingredienser,
du allerede har derhjemme. Du kan gemme dine yndlingsforslag som favoritter.

**Problem den løser:** madspild og uinspireret madlavning. I stedet for at søge
efter en opskrift og så opdage du mangler halvdelen af ingredienserne, tager
appen udgangspunkt i det, du *allerede har*.

**Ingen AI/LLM:** opskriftsforslagene kommer fra et fast katalog af opskrifter
(`backend/data/recipe_catalog.py`). `RecipeService` matcher dine ingredienser
mod kataloget og rangerer resultaterne efter, hvor mange ingredienser du
allerede har til hver opskrift. Det gør appen 100% offline, deterministisk og
nem at teste — og nem at forklare, fordi der ikke er en sort boks involveret.

## Arkitektur

Applikationen er delt i to selvstændige processer, og backend følger
MVC-mønsteret (Model-View-Controller) for at adskille ansvar:

```
┌───────────────────┐        HTTP/JSON        ┌───────────────────────────────┐
│     Streamlit      │ ───────────────────────▶│             Flask              │
│    (frontend/)      │                        │           (backend/)            │
│                     │                        │                                 │
│  = View             │                        │  controllers/  = Controller    │
│  Viser data,         │                        │   modtager HTTP-kald,          │
│  sender requests,    │                        │   validerer input, returnerer  │
│  indeholder ingen     │                        │   JSON                         │
│  forretningslogik    │                        │                                 │
│                     │                        │  services/     = matcher/ranker │
│                     │                        │   RecipeService sammenligner    │
│                     │                        │   ingredienser mod kataloget     │
│                     │                        │                                 │
│                     │                        │  data/         = fast katalog   │
│                     │                        │   recipe_catalog.py (fiktiv data)│
│                     │                        │                                 │
│                     │                        │  models/       = Model          │
│                     │                        │   Ingredient, Recipe (domæne),  │
│                     │                        │   FavoriteRepository (SQLite)   │
└───────────────────┘                        └───────────────────────────────┘
```

**Hvorfor adskilt sådan?**

- **Model** (`backend/models/`) kender hverken til Flask eller Streamlit. `Recipe`
  og `Ingredient` er rene Python-objekter. `FavoriteRepository` er den eneste
  klasse, der kender til SQL — hvis databasen skulle skiftes ud i morgen, er det
  den eneste fil, der skal ændres.
- **Controller** (`backend/controllers/`) oversætter HTTP-forespørgsler til kald
  på servicen og returnerer JSON. Ingen forretningslogik ligger her.
- **View** (`frontend/streamlit_app.py`) ved intet om SQLite eller hvordan
  opskrifter findes — den taler kun med Flask-API'et over HTTP, ligesom enhver
  anden klient kunne gøre.
- `backend/services/recipe_service.py` holder selve matching-logikken adskilt
  fra både data (`recipe_catalog.py`) og controller. Kataloget sendes ind via
  konstruktøren (dependency injection), så tests kan bruge et lille test-katalog
  i stedet for det rigtige — og kataloget kunne i princippet skiftes ud med en
  database eller et eksternt API uden at controlleren skal ændres.

## Projektstruktur

```
backend/
  config.py                    # Konfiguration (DB-sti) ét sted
  database.py                  # SQLite-forbindelse og tabel-opsætning
  app.py                       # Flask app factory
  data/
    recipe_catalog.py           # Fast liste af fiktive opskrifter
  models/
    ingredient.py               # Ingredient (domæneobjekt)
    recipe.py                   # Recipe (domæneobjekt)
    favorite_repository.py      # Gemmer/henter/sletter favoritter i SQLite
  services/
    recipe_service.py           # Matcher og rangerer opskrifter fra kataloget
  controllers/
    recipe_controller.py        # POST /api/recipes/suggest
    favorite_controller.py      # GET/POST/DELETE /api/favorites
frontend/
  streamlit_app.py             # Hele brugergrænsefladen
tests/
  test_recipe.py
  test_favorite_repository.py
  test_recipe_service.py
run.py                         # Starter Flask-serveren
Dockerfile                     # Fælles image for både backend og frontend
docker-compose.yml             # Starter begge services og kobler dem sammen
```

## Kom i gang med Docker (anbefalet — ingen Python nødvendig)

Den nemmeste måde at køre appen på, da man kun behøver Docker installeret:

```bash
git clone https://github.com/Aden0020/opskrift-fra-koeleskab.git
cd opskrift-fra-koeleskab
docker compose up --build
```

Åbn derefter **http://localhost:8502** i browseren. Backend kører på
`http://localhost:5050`. Stop med `Ctrl+C`, eller fjern alt igen med:

```bash
docker compose down -v
```

`docker-compose.yml` starter to containere — én for Flask-backend'en og én
for Streamlit-frontend'en — der taler sammen over et internt Docker-netværk
(frontend'en kalder backend'en på adressen `http://backend:5050`, hvor
`backend` er servicenavnet fra `docker-compose.yml`, ikke `localhost`).
Favoritterne gemmes i et navngivet volume (`favorites-data`), så de ikke
forsvinder når containeren genstartes.

## Kom i gang uden Docker (lokal udvikling)

### 1. Installér dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Ingen API-nøgle eller `.env`-fil nødvendig — appen virker helt offline.

### 2. Start backend (Flask)

```bash
python run.py
```

Kører på `http://127.0.0.1:5050` (ikke port 5000 — den bruges ofte af macOS'
egen AirPlay-modtager, hvilket giver et forvirrende 403-svar i stedet for en
fejl om optaget port). Sæt evt. `FLASK_PORT` i miljøet for at bruge en anden.

### 3. Start frontend (Streamlit) — i en ny terminal

```bash
source .venv/bin/activate
streamlit run frontend/streamlit_app.py
```

Åbner automatisk i browseren, typisk på `http://localhost:8501`. Hvis den
port allerede er optaget af et andet projekt, så kør i stedet:

```bash
streamlit run frontend/streamlit_app.py --server.port 8502
```

## Kør tests

```bash
pytest
```

Testene bruger et lille test-katalog (se `tests/test_recipe_service.py`) i
stedet for det rigtige, så de er hurtige og uafhængige af produktionsdata.

## API-endpoints

| Metode | Endpoint                  | Beskrivelse                              |
|--------|----------------------------|-------------------------------------------|
| POST   | `/api/recipes/suggest`     | Modtager `{"ingredients": [...]}`, returnerer matchende opskrifter fra kataloget |
| GET    | `/api/favorites`           | Returnerer alle gemte favoritter          |
| POST   | `/api/favorites`           | Gemmer en opskrift som favorit            |
| DELETE | `/api/favorites/<id>`      | Sletter en favorit                        |

## Begrænsninger

Matchingen er baseret på eksakt tekststreng (normaliseret til små bogstaver),
ikke fuzzy matching — "tomat" matcher ikke "tomater". Det er en bevidst
afgrænsning for at holde løsningen simpel og 100% forklarbar; en oplagt
fremtidig forbedring er at normalisere ental/flertal eller bruge synonymer.

## Git-workflow

Projektet er bygget i feature-branches, der er merget ind i `main` ét lag ad
gangen: `chore/project-setup` → `feature/models` → `feature/recipe-service` →
`feature/flask-api` → `feature/streamlit-frontend` → `fix/python39-compat` →
`feature/tests` → `docs/readme` → `feature/mock-recipe-data` (erstattede det
oprindelige LLM-kald med et fast, fiktivt opskriftskatalog) →
`fix/port-conflicts` → `feature/docker` (tilføjede Docker-opsætning så appen
kan køres uden lokal Python-installation).
