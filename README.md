# Smoke & Mirrors Prototype

Prototype: Seller Growth Studio - Weekly Listing Action Card

Open locally:

```bash
cd /Users/dar/.openclaw/workspace/aiph2/questlog/prototypes/smoke-and-mirrors
python3 -m http.server 3138
```

URL: `http://127.0.0.1:3138/`

## Test Signal

Primary signal: seller selects `Zrobię to` after opening the explanation.

Success threshold:

- 4/5 understand what action is recommended without explanation.
- 3/5 select `Zrobię to`.
- 2/5 say they would pay for recurring Seller Growth Studio or accept visibility/success-based fee.

Failure threshold:

- Fewer than 3/5 understand the action.
- Fewer than 2/5 select `Zrobię to`.
- Main objection is distrust of benchmark or unclear peer group.

