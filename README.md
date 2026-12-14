# 🥘 Opskrift fra køleskabet

Eksamensprojekt. En applikation der foreslår opskrifter ud fra de ingredienser,
du allerede har derhjemme, ved hjælp af en AI-model (Mistral). Du kan gemme dine
yndlingsforslag som favoritter.

**Problem den løser:** madspild og uinspireret madlavning. I stedet for at søge
efter en opskrift og så opdage du mangler halvdelen af ingredienserne, tager
appen udgangspunkt i det, du *allerede har*.

## Arkitektur

Applikationen er delt i to selvstændige processer, og backend følger
MVC-mønsteret (Model-View-Controller) for at adskille ansvar:

```
┌─────────────────┐        HTTP/JSON        ┌──────────────────────────────┐
│    Streamlit     │ ───────────────────────▶│            Flask              │
│   (frontend/)     │                        │          (backend/)            │
│                   │                        │                                │
│  = View           │                        │  controllers/  = Controller   │
│  Viser data,       │                        │   modtager HTTP-kald,         │
│  sender requests,  │                        │   validerer input, returnerer │
│  indeholder ingen   │                        │   JSON                        │
│  forretningslogik  │                        │                                │
│                   │                        │  services/     = (mellem C/M)  │
│                   │                        │   RecipeService kalder Mistral │
│                   │                        │   API og bygger Recipe-objekter│
│                   │                        │                                │
│                   │                        │  models/       = Model         │
│                   │                        │   Ingredient, Recipe (domæne), │
│                   │                        │   FavoriteRepository (SQLite)  │
└─────────────────┘                        └──────────────────────────────┘
```

**Hvorfor adskilt sådan?**

- **Model** (`backend/models/`) kender hverken til Flask eller Streamlit. `Recipe`
  og `Ingredient` er rene Python-objekter. `FavoriteRepository` er den eneste
  klasse, der kender til SQL — hvis databasen skulle skiftes ud i morgen, er det
  den eneste fil, der skal ændres.
- **Controller** (`backend/controllers/`) oversætter HTTP-forespørgsler til kald
  på modellen/servicen og returnerer JSON. Ingen forretningslogik ligger her.
- **View** (`frontend/streamlit_app.py`) ved intet om SQLite eller Mistral — den
  taler kun med Flask-API'et over HTTP, ligesom enhver anden klient kunne gøre.
- `backend/services/recipe_service.py` er et ekstra lag, fordi kald til et
  eksternt AI-API er noget andet end at læse/skrive til en model — det gør koden
  nemmere at teste (vi mocker HTTP-kaldet i stedet for modellen).

## Projektstruktur

```
backend/
  config.py                    # Al konfiguration (API-nøgle, DB-sti) ét sted
  database.py                  # SQLite-forbindelse og tabel-opsætning
  app.py                       # Flask app factory
  models/
    ingredient.py               # Ingredient (domæneobjekt)
    recipe.py                   # Recipe (domæneobjekt)
    favorite_repository.py      # Gemmer/henter/sletter favoritter i SQLite
  services/
    recipe_service.py           # Bygger prompt, kalder Mistral API, parser svar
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
```

## Kom i gang

### 1. Installér dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Sæt din Mistral API-nøgle

Kopiér `.env.example` til `.env` og indsæt din nøgle (kan oprettes gratis på
[console.mistral.ai](https://console.mistral.ai/)):

```bash
cp .env.example .env
```

```
MISTRAL_API_KEY=din_rigtige_nøgle
```

### 3. Start backend (Flask)

```bash
python run.py
```

Kører på `http://localhost:5000`.

### 4. Start frontend (Streamlit) — i en ny terminal

```bash
source .venv/bin/activate
streamlit run frontend/streamlit_app.py
```

Åbner automatisk i browseren, typisk på `http://localhost:8501`.

## Kør tests

```bash
pytest
```

Testene mocker både SQLite (via en midlertidig testdatabase) og Mistral API'et
(via `monkeypatch`), så de kører hurtigt og uden en rigtig API-nøgle.

## API-endpoints

| Metode | Endpoint                  | Beskrivelse                              |
|--------|----------------------------|-------------------------------------------|
| POST   | `/api/recipes/suggest`     | Modtager `{"ingredients": [...]}`, returnerer opskriftsforslag |
| GET    | `/api/favorites`           | Returnerer alle gemte favoritter          |
| POST   | `/api/favorites`           | Gemmer en opskrift som favorit            |
| DELETE | `/api/favorites/<id>`      | Sletter en favorit                        |

## Git-workflow

Projektet er bygget i feature-branches, der er merget ind i `main` ét lag ad
gangen: `chore/project-setup` → `feature/models` → `feature/recipe-service` →
`feature/flask-api` → `feature/streamlit-frontend` → `feature/tests` →
`docs/readme`.
