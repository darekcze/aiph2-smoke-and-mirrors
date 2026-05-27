# Prototyp Smoke & Mirrors

Prototyp: Studio Wzrostu Sprzedawcy - Tygodniowa karta działań dla listingów

Uruchom lokalnie:

```bash
cd /Users/dar/.openclaw/workspace/aiph2/questlog/prototypes/smoke-and-mirrors
python3 -m http.server 3138
```

URL: `http://127.0.0.1:3138/`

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
