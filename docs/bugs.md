# Bugs from the owner (keep every report here; mark fixed + whether it is live)

| # | Date | Where | Bug | Status |
|---|---|---|---|---|
| 1 | 2026-12-22 | Asset page (e.g. /eth/), desktop | «Новини» dropdown in the header opens UNDER the sticky section bar (Огляд · Графік · Аналіз…), items are cut off | Fixed in code 18.12 (menus above the sticky bar), checked again 22.12 locally — goes live with the next deploy |
| 2 | 2026-12-22 | /memes/ | Networks + search row hidden (cabinet .mbar clashed with memes .mbar) | Fixed 22.12 — next deploy |
| 3 | 2026-12-19 | Asset pages | Market cap under $1B showed «0,0 млрд» | Fixed 19.12 — next deploy |
| 4 | 2026-12-18 | Asset pages | Chart layout changed, text jumped on price ticks, analysis layout | Fixed 18.12 — next deploy |
| 5 | 2026-12-21 | All languages | x-default hreflang pointed at uk-only news (302); Filipino code fil → tl | Fixed 21.12 — next deploy |
| 6 | 2026-12-22 | /crypto-exchanges/<id>/ | Raw «{x}» in the data note; English CoinGecko notice box on uk pages; phone overflow | Fixed 22.12 — next deploy |
| 7 | 2026-12-22 | /fear-and-greed/ | Title promised «що було далі» but the block was missing | Fixed 22.12 — next deploy |

Owner: earlier bug screenshots from the start of the 2026-12-21/22 session may be missing here (context was compacted) — re-check them when he resends.
| 8 | 2026-12-22 | /deposits-ukraine/ | Language switcher + hreflang en/x-default pointed to /en/deposits-ukraine/ (404) | Fixed 22.12 (owner «так»: uk + ru only) — deploy 22.12 |
| 9 | 2026-12-22 | Site audit (4 agents) | Header too wide at 1280–1440 px, phone sideways scroll, red positive $ change, stale «Усі мої гроші», empty exchange table / Hyperliquid without API, converter date cut, invest calc 119 payments, raw ISO dates | Fixed 22.12 — deploy 22.12. Left for later: Polymarket block in English, dot/comma in some numbers, floating Support/AI buttons on phones, «Калькулятор» tab scroll, inflation years before 1996 |
| 10 | 2026-12-23 | Asset pages | News list at the bottom (hot_more) skipped the newest brief about the asset (left over from the removed top box) | Found by the news task, fixed 23.12 — next deploy |

- 2026-12-24 Asset header «скаче»: price/24 h pill/change got huge reserved widths from the text layout lock, the pill stretched across the card and squeezed the H1 (screens: ETH page). Fixed: lock no longer touches .ahead2 + CSS min-width:0!important there (holds even with the old JS). Status: fixed in code, live with the next deploy.
