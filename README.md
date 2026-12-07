# Dutch finance reference data

Small, sourced reference tables that Dutch bookkeeping and finance code needs again and again, as plain CSV with a tiny Python example. Maintained by [Thred](https://thredfi.com/), the AI-native finance function for companies and accounting firms, on the accounting software you already use.

| File | What it holds | Source |
|---|---|---|
| `data/wettelijke_handelsrente.csv` | Dutch statutory commercial interest rate (wettelijke handelsrente, art. 6:119a BW) per half-year since 2016 | Rijksoverheid, "Hoe hoog is de wettelijke rente?"; rule in art. 6:120 lid 2 BW (ECB main refinancing rate on 1 January or 1 July plus 8 percentage points); open data set `w_r_day_wettelijkerente` on data.overheid.nl |
| `data/incassokosten_staffel.csv` | Scale for statutory extrajudicial collection costs (buitengerechtelijke incassokosten): minimum EUR 40, maximum EUR 6,775 | Besluit vergoeding voor buitengerechtelijke incassokosten; art. 6:96 BW |
| `data/btw_aangifte_deadlines.csv` | Final date of receipt for the Dutch VAT return and payment (btw-aangifte), monthly, quarterly and annual, 2026 and 2027 | Belastingdienst list for 2026; 2027 derived from the rule "last day of the month after the period" and marked as such |
| `python/wettelijke_handelsrente.py` | Example: interest and collection costs for a late B2B invoice | This repository |

## Use

```bash
python3 python/wettelijke_handelsrente.py
# Wettelijke handelsrente: EUR 301.76
# Incassokosten:           EUR 625.00
```

The same calculation runs in the browser at [thredfi.com/nl/tools/wettelijke-handelsrente-berekenen](https://thredfi.com/nl/tools/wettelijke-handelsrente-berekenen/). Every VAT date with its source is explained in [Dutch VAT return deadlines 2026 and 2027](https://thredfi.com/guides/dutch-vat-return-deadlines-2026-2027/).

## Notes

- `valid_to` is empty for the rate that currently applies. A new rate starts on each 1 January and 1 July; this file is updated when Rijksoverheid publishes it.
- The 2027 VAT dates follow the published rule. Check them against the Belastingdienst list once it appears.
- Estimates only, not legal or tax advice.

## Licence

Data: CC BY 4.0, credit "Thred (thredfi.com)". Code: MIT.

## Changes

- 2026-12-07: first release (rates to 1 July 2026, VAT deadlines 2026 and 2027).
