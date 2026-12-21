# Prototyp Smoke & Mirrors

Prototyp: Studio Wzrostu Sprzedawcy - Tygodniowa karta działań dla listingów

Uruchom lokalnie:

```bash
cd /Users/dar/.openclaw/workspace/aiph2/questlog/prototypes/smoke-and-mirrors
python3 -m http.server 3138
```

URL: `http://127.0.0.1:3138/`

## Testy przed commitem

W katalogu głównym klonu utwórz środowisko Python 3.10 lub nowszego i przygotuj Chromium.

```bash
python3 -m venv .venv-ci
.venv-ci/bin/python -m pip install --only-binary=:all: --require-hashes -r scripts/ci/requirements.lock
.venv-ci/bin/python -m playwright install chromium
git config --local core.hooksPath .githooks
```

Na Windows w Git Bash użyj `.venv-ci/Scripts/python.exe`. Gdy klon ma własny
menedżer hooków, dodaj do jego pre-commit wywołanie `.githooks/pre-commit`.
Z lokalnym Chromium można użyć zmiennej `SMOKE_CHROMIUM` z bezwzględną ścieżką do
programu. Zwykły commit testuje zawartość indeksu na widoku desktopowym i mobilnym.
Test można też uruchomić bezpośrednio przez `.venv-ci/bin/python scripts/ci/smoke.py`.

GitHub Actions uruchamia te same interakcje na dokładnym SHA po pushu na gałąź
w tym repozytorium. Jednorazowy runner używa Chromium z Debiana i udostępnia
procesowi testów kopię projektu tylko do odczytu oraz wyłącznie loopback.

## Live deploy

Repo jest przygotowane do prostego deployu statycznego.

### Vercel

1. Zaloguj się do `vercel.com`.
2. Wybierz `Add New...` -> `Project`.
3. Importuj repo `darekcze/aiph2-smoke-and-mirrors`.
4. Zostaw domyślne ustawienia i kliknij `Deploy`.

### Netlify

1. Zaloguj się do `app.netlify.com`.
2. Wybierz `Add new project` -> `Import an existing project`.
3. Podłącz GitHub i wybierz repo `darekcze/aiph2-smoke-and-mirrors`.
4. Zostaw domyślne ustawienia i kliknij `Deploy site`.

## Sygnał testowy

Główny sygnał: sprzedawca wybiera `Zrobię to` po otwarciu wyjaśnienia.

Próg sukcesu:

- 4/5 rozumie, jakie działanie jest rekomendowane, bez dodatkowego wyjaśnienia.
- 3/5 wybiera `Zrobię to`.
- 2/5 deklaruje, że zapłaciłoby za cykliczne Studio Wzrostu Sprzedawcy albo zaakceptowałoby model oparty na widoczności lub wyniku.

Próg porażki:

- Mniej niż 3/5 rozumie rekomendowane działanie.
- Mniej niż 2/5 wybiera `Zrobię to`.
- Główny zarzut to brak zaufania do benchmarku albo niejasna grupa porównawcza.
