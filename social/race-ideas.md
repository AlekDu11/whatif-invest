# Race videos ("$100 a month in A vs B vs C") — X + Telegram, every 2 days

Made with `python3 scripts/race_video.py <ids...> --amt 100 [--since YYYY-MM] --lang en --out content/video/<slug>.mp4`
(ids from data/market.json; 2–4 assets; default start = the youngest asset's first month). Inspired by animated "since launch"
comparisons that get thousands of views on crypto X. Keep the matchup a real question people argue about.

TEMPLATE v2 (owner 2026-11-25: «top — keep this template»): real logos in coloured rings (big in the header, at each line end and on the final ranking), crown + pulsing glow on the current leader, subtle $ / coin symbols drifting up in the background, labels stacked so they never overlap. Do not change the look without the owner. Check the extracted frame: every asset must show its real logo (not a 3-letter badge) — if one is missing, pick another matchup or note it.

TEMPLATE v3 (owner 2026-12-04: «давай завтра спробуємо у новому форматі» — trial from 2026-12-05): `python3 scripts/race_video_v3.py <ids> [--since YYYY-MM] --out …` (+ `--fmt 9x16` for TikTok/Reels/Shorts). 2-s hook intro (thumbnail), area chart, dashed «invested» line, story banners (lead changes, −50 % from a peak), peak markers, ~30 s, profit finale. Monthly closes from data/market.json; `--daily <json>` takes daily closes ({id: {d0, c[]}}) when available. 2-asset rivalries work best. X text = a hook question with cashtags, no results (the video shows them).

## TikTok + Facebook (+ Instagram, YouTube Shorts) — automatic since 2026-12-06 (owner: «паралельно з X і Telegram, щоб усе робилось регулярно»)
Tested 2026-12-06 with msft-googl-amzn (TikTok https://www.tiktok.com/@whatifstack/video/7716220336404286740, Facebook reel on the Arti Trader profile).
- File: render the 9:16 copy (`--fmt 9x16`), re-encode `ffmpeg -i in.mp4 -c:v libx264 -preset veryfast -crf 33 -pix_fmt yuv420p -movflags +faststart -an social/video9/<slug>.mp4` (≈1.4 MB — must stay ≤ 1.4 MB for the hash hand-off), commit + push, note the commit SHA.
- Hand-off (TikTok/Facebook CSP blocks fetch from GitHub; popups open in the same tab): on https://whatifstack.com/en/ run JS: fetch `https://raw.githubusercontent.com/AlekDu11/whatif-invest/<sha>/social/video9/<slug>.mp4`, FileReader → base64, `location.href = '<target>#wisf=<slug>.mp4:' + b64`. On the target page (wait ~3 s): decode location.hash into `window.__wv = new File([...], '<slug>.mp4', {type:'video/mp4'})`, then `history.replaceState(null,'',location.pathname)`.
- TikTok (@whatifstack, target https://www.tiktok.com/tiktokstudio/upload): set `input[type=file].files` (DataTransfer with __wv) + dispatch change. Caption: NEVER execCommand/typing into the Draft.js editor (it crashed the page once) — select the editor's whole contents with a Range and dispatch ONE ClipboardEvent('paste') with text/plain; the file name «<slug>» stays in front → select exactly that text with a Range and press the real Delete key. Caption = hook question + «Watch to the end. Past results, not a forecast.» + 4–5 hashtags incl. #whatifstack. Sound: open «Аудіозаписи» (Sounds) in the editor, pick the first recommended track, lower its volume so the video stays readable; if anything fails, publish without sound. «Хто може бачити» must be «Усі» (Everyone). Click «Опублікувати», then the dialog's «Опублікувати» («Продовжити публікацію?» while checks run). URL from https://www.tiktok.com/tiktokstudio/content (`a[href*="/video/"]`, first one); the list shows privacy «Усі».
- Facebook (profile «Arti Trader», target https://www.facebook.com/): patch `HTMLInputElement.prototype.click` so a file input's click() sets files to __wv; click the «Фото/видео» button via its `find` ref → dialog «Создать публикацию» with the video; audience must read «Доступно всем»; caption = ONE paste event of text/plain into the dialog's [contenteditable=true]; click «Опубликовать» (find ref). It appears as a reel after ~30 s on https://www.facebook.com/arti.trader.39/ (`a[href*="/reel/"]`).
- YouTube Shorts (channel «Whatifstack», tested 2026-12-06: https://youtube.com/shorts/BB0gdjcb3OE): no hand-off needed — on https://studio.youtube.com/channel/UCarBJLgxVEUKXliQaoj72bA/videos/upload?d=ud the page CAN fetch the raw GitHub MP4 directly; set it on `input[type=file]` + change. Title/description: `ytcp-uploads-dialog #textbox` [0]/[1] — focus, execCommand selectAll + insertText. Click radio `tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]`. Then go to the «Доступ» step with REAL clicks (JS clicks on #next/#done left it as a draft), expand «Сохранить или опубликовать» if collapsed (do NOT open «Запланировать публикацию»), real click on «Открытый доступ», then the bottom button must read «Опубликовать» — real click. Check the Shorts list shows «Для всех». Owner 2026-12-06: «Опубликовать» can be pressed while YouTube is still checking the video — it finishes the check and goes public by itself; do not wait for the check.
- Notes 2026-12-07: X hash route landed on /compose/post with a spinner composer — the 2nd attach call (≤38 s wait) found the fileInput. TikTok: the first real Delete after the Range selection did nothing (a screenshot in between?) — re-check innerText and press Delete again; sound volume = set the editor's hidden input[type=range] (first one, dB −60…20) to −15 with the native value setter + input/change; the editor's «Зберегти» is off-screen at 1024 px — JS click on it works; a fresh upload shows «Тільки я / Контент на перевірці» for ~2 min, then «Усі». YouTube: execCommand into #textbox failed this time (title kept the file name) — real click on the title, ctrl+a, type; real click on the description, then execCommand insertText worked; «Проверка видео ещё продолжается» dialog → its «Опубликовать».
- Notes 2026-12-07 evening: TikTok — the editor's preview kept saying «Оригінальний аудіозапис» after «Зберегти», but reopening «Аудіозаписи» showed the track still on the timeline (saved); the first «Опублікувати» click by find ref only scrolled — a coordinate click on the red button opened the confirm dialog. YouTube: a batch click right after the upload failed («page size changed») — take a screenshot first; a real click on the «Доступ» step header goes straight to the visibility step.
- Notes 2026-12-08 morning: X hash route again landed on /compose/post with a phone-width home and no fileInput for 2 calls — clicking the floating «Post» button (≈722,520 in the 800 frame) gave an inline composer, the fileInput attached at once, Ready in seconds. TikTok: Delete needed a 2nd Range + Delete again; sound volume via the range input worked. Facebook: after «Опубликовать» a toast «Ваша публикация обрабатывается» — the reel showed on the profile ~2 min later. YouTube: real click on the title, ctrl+a, type; description via execCommand worked; real click on «Доступ» → «Открытый доступ» → «Опубликовать» → «Проверка видео ещё продолжается» → its «Опубликовать».
- Notes 2026-12-08 evening: X — do NOT press Escape in the composer to close the cashtag popup: it closed the dialog and the tab went back to whatifstack.com (nothing posted); redo the hash hand-off and just keep typing (Enter after a line ending in an emoji is safe). TikTok published straight to the content list after the first «Опублікувати» (no confirm dialog this time); the button sat off-screen — scrollIntoView, then a coordinate click. Facebook: the dialog's [contenteditable] is not inside [role=dialog] in the DOM any more — use the only/first [contenteditable=true].
- Notes 2026-12-10 evening: all routes as before; TikTok Delete again needed a 2nd Range + Delete; YouTube visibility step showed a new «Рекомендуем оставить ограниченный доступ» banner that pushed «Опубликовать» lower — zoom/screenshot before the coordinate click.
- Notes 2026-12-11 morning: all routes worked first time (X fileInput attached in the first call, Ready in ~6 s; TikTok Delete again needed a 2nd Range + Delete; FB reel on the profile within ~1 min; YouTube as before). X turned the cashtag $ATOM into a smart tag shown as «cosmos:native» in full_text — fine, it renders as a token chip. TikTok: the 2026-12-08 jnj-pfe-mrk video still shows privacy «Тільки я» with 0 views (not changed — owner to check).
- Notes 2026-12-11 evening: all routes worked first time (X Ready in ~8 s; TikTok Delete again needed a 2nd Range + Delete, then the «Продовжити публікацію?» dialog's «Опублікувати» by find ref; FB reel on the profile within ~2 min; YouTube as before).
- Notes 2026-12-12 morning: all routes worked first time (X Ready in ~8 s; TikTok Delete again needed a 2nd Range + Delete; first «Опублікувати» went straight to the content list). YouTube: setting the file on the page's input right after navigation did nothing (dialog stayed empty) — set it again a few seconds later on `ytcp-uploads-file-picker input[type=file]`. FB reel showed on the profile within ~2 min.
- Notes 2026-12-12 evening: all routes worked first time (X fileInput attached in the first call, Ready in ~8 s; TikTok Delete again needed a 2nd Range + Delete; first «Опублікувати» went straight to the content list; YouTube: the file set right after navigation (after a 6-s wait) took at once).
- Notes 2026-12-13 morning: all routes worked first time (X fileInput attached in the first call, Ready in ~8 s; TikTok Delete again needed a 2nd Range + Delete; first «Опублікувати» went straight to the content list; FB reel on the profile within ~1 min — the newest reel is not always first in the profile's a[href*=/reel/] list, take the link inside the post article that contains the caption; YouTube file took after a 6-s wait).
- Notes 2026-12-13 evening: all routes worked first time (X fileInput attached in the first call, Ready in ~8 s; TikTok first JS call after the hash hand-off errored «went to a different page» — rerun; Delete again needed a 2nd Range + Delete; first «Опублікувати» went straight to the content list; FB reel link inside the caption's post article; YouTube file took after a 6-s wait).
- Notes 2026-12-14 morning: all routes worked (X: first attach call found no fileInput (spinner composer), the 2nd call attached at once, Ready in ~8 s; TikTok Delete again needed a 2nd Range + Delete; first «Опублікувати» went straight to the content list; FB reel link inside the caption's post article; YouTube file took after a 6-s wait).
- Notes 2026-12-14 evening: all routes worked first time (X fileInput attached in the first call, Ready in ~8 s; TikTok Delete again needed a 2nd Range + Delete; first «Опублікувати» went straight to the content list; FB reel link inside the caption's post article; YouTube file took after a 6-s wait; Telegram msg 1561).
- Notes 2026-12-15 morning: X spinner composer for 2 attach calls, the 3rd (input[type=file]) attached, Ready in ~5 s; profile timeline shows no view counts in the hidden pane — status pages' analytics link gives them. TikTok Delete again needed a 2nd Range + Delete; «Продовжити публікацію?» dialog → its «Опублікувати» by find ref. FB reel link inside the caption's post. YouTube file took after a 6-s wait.
- Instagram: only when the owner is signed in (instagram.com / studio.youtube.com) — same file + hand-off; if signed out, skip silently and mention it in the final lines. Never type passwords or codes.

## TikTok / YouTube Shorts copy (owner 2026-11-29)
Every run also renders a 9:16 version for the owner to upload to TikTok and YouTube Shorts himself:
`python3 scripts/race_video.py <same ids> --amt 100 [--since …] --lang en --fmt 9x16 --out <scratchpad>/<slug>-9x16.mp4`
(1080x1920, UI-safe margins, higher bitrate ~2 MB). NOT committed to the repo (keeps the repo small). Hand it over with SendUserFile
(file_uuid) → device_commit_files to `C:\Users\Valid\Videos\WhatIfStack\<YYYY-MM-DD> <slug> 9x16.mp4` (folder granted 2026-11-29).
If the computer is offline, the SendUserFile card in the run is the copy.
Owner 2026-12-04: one folder for TikTok / Instagram / YouTube — `C:\Users\Valid\Videos\WhatIfStack\TikTok Insta YouTube\` (the Desktop cannot be connected). Name = `<YYYY-MM-DD> <Name A> vs <Name B> vs <Name C>.mp4` — VIDEO ONLY, no caption/text files (owner 2026-12-04). All 30 race videos up to 2026-12-04 were re-rendered there on 2026-12-04 (numbers as of that day).

## How to post (tested 2026-11-17)
- **X** blocks downloads from other sites (CSP), and the built-in browser opens popups in the same tab. Hand-off via URL
  fragment: navigate the tab to `https://whatifstack.com/x-relay.html?vid=/assets/video/<slug>.mp4&to=x&hash=1` (the video
  must be deployed: content/video/ -> /assets/video/). It redirects to `x.com/compose/post#wisf=<name>:<base64>`. Then in ONE
  javascript_tool call: decode `location.hash` into a File (video/mp4) right away, wait for `[role=dialog]
  input[data-testid=fileInput]` (only the dialog's input — the home page has its own), set `.files` via DataTransfer and
  dispatch `change` (the dialog input can take ~30 s to appear in a hidden pane — keep the File in window and retry); wait until `[role=dialog] [data-testid=attachments]` says "Ready". Type the text by clicking the
  dialog's "What's happening?" box and typing line by line (Enter for new lines), then click `[role=dialog]
  [data-testid=tweetButton]`. If the video is not deployed yet (Vercel skips commits without `[deploy]`), do the relay step yourself: on any whatifstack.com page fetch the raw.githubusercontent.com MP4, base64 it and set location.href to `https://x.com/compose/post#wisf=<slug>.mp4:<base64>`. Tested 2026-11-20 and 2026-11-21 (works: fetch on whatifstack.com/en/, then location.href to the hash URL, one JS call decodes+attaches): raw URL by commit SHA (raw.githubusercontent.com/.../<sha>/content/video/...) works right after push while /main/ still 404s for a few minutes (CDN cache); in Telegram the JS .click() on the modal send button did nothing — a real left_click on it sends. Tested again 2026-11-22: in a hidden pane the dialog's fileInput can need ~60 s — store the File in window.__wisFile in a short JS call (≤40 s, the tool times out at 45 s), then attach in a second call; the profile timeline may not render in a hidden pane — read the new status id from the UserOriginalsTimeline response (read_network_requests) and views from each /status/ page's analytics link. Tested 2026-11-23: on x.com/compose/post in a hidden pane the composer had no [role=dialog] wrapper — the dialog selector never matched; the page's only `input[data-testid=fileInput]` was the composer's and worked (Ready in ~5 s). Tested 2026-11-23 evening: same route worked; this time the composer DID have [role=dialog] (two tweetTextarea_0 on the page — use the one inside the dialog); X views of all posts at once: on x.com/WhatIfStack scroll and read a[href$=/analytics] aria-labels (works in a hidden pane). Telegram: after send the list may not show the new message until you reopen the channel from the chat list. Tested 2026-11-24 morning: same route; the page's only fileInput took the video (Ready), then a [role=dialog] composer appeared holding it — type into the dialog's textbox (find "Post text" gives 2 refs; use the one inside the dialog). Profile timeline stayed empty in the hidden pane; views via each /status/<id> page's a[href$=/analytics] innerText (works hidden); new status id from the UserOriginalsTimeline response. Tested 2026-11-26: same route (raw by SHA, fetch on whatifstack.com/en/, hash decode, page's only fileInput → Ready in seconds); the dialog appears after attach and earlier find refs go stale — re-run find, the dialog's "Post" is the first generic "Post" match. Tested 2026-11-27: same route; after the dialog appeared, clicking the dialog textbox by find ref left focus elsewhere (typed text went nowhere) — a coordinate left_click on the dialog's "What's happening?" line worked; verify with [role=dialog] [data-testid=tweetTextarea_0] after the first line. Post button: coordinate click from its getBoundingClientRect × (screenshot frame / innerWidth). Status pages showed views for older posts but "none" for a post ~7 h old. Telegram: the modal send button had class "disabled" but a real left_click on it sent. Tested 2026-11-28 evening: same route again (Post coordinate click; status id from the CreateTweet response body via read_network_requests). Telegram list showed old messages until the scroll-to-bottom arrow was clicked. Tested 2026-11-28: same route (raw by SHA, hash decode, page's only fileInput → Ready in seconds; Post by coordinate click); profile timeline still empty in the hidden pane, status pages give views. Tested 2026-11-29 morning: same route (raw by SHA, hash decode, page's only fileInput → Ready in ~5 s; typing without a click went straight into the dialog's textbox; Post by coordinate click = rect × 0.625; status id from the CreateTweet response). Tested 2026-11-29 evening: same route (click the dialog's "What's happening?" first, then type; Post at rect × 0.78 in the 800-px frame). Telegram: after send the open list stayed stale even after reload — clicking the WhatIfStack row in the chat list (find "WhatIfStack" → button) showed the new message. Tested 2026-12-06 morning (v3 trio): same route, the page's only fileInput attached in the first call, Ready in ~8 s; click "What's happening?" then type; Post at rect × 0.78. v3 finale fixed for 3 assets (rows 215 px, 64-px profit figure — the 92-px one ran into the bars). Tested 2026-12-05 evening (v3): same route, the page's only fileInput attached in the first call, Ready in ~8 s; Post at rect × 0.78; Telegram same as before (msg 1534). Cashtag note: tickers with a dot (BRK.B) get the plain name. Tested 2026-12-05 morning (first v3 video): hash decode → File, first 35-s wait found no fileInput (composer spinner), a second call with input[type=file] attached at once, Ready in ~8 s; click "What's happening?" then type; Post at rect × 0.78; status id from the CreateTweet response. Tested 2026-12-04 evening: same route worked first time (raw by SHA, hash decode → page's only fileInput → Ready in a few seconds, account link /WhatIfStack; click "What's happening?" then type; Post at rect × 0.78; status id from the CreateTweet response). Telegram: patched click + Attach → Photo or Video, caption via keydown/execCommand, real click on the modal send icon; clicking the WhatIfStack chat row showed the new message. Tested 2026-12-04 morning: hash route landed on x.com/compose/post in a phone-width layout with NO composer and no file input for ~2 min — clicking the floating «Post» button (bottom right) opened the composer (it ended up as the inline /home composer); the fileInput was there at once, Ready in seconds; Post at rect × 0.78; status id from the CreateTweet response. Git: the checkout was a detached HEAD — push with `git push origin HEAD:main`. Tested 2026-12-03 evening: same route; fileInput appeared within seconds and Ready in ~5 s; Post at rect × 0.78; Telegram send at rect × 0.78, list stale until the WhatIfStack chat row was clicked. Tested 2026-12-03: same route (raw by SHA, hash decode → File; the dialog first showed a spinner and no fileInput for ~75 s — a third call with input[type=file] attached it, Ready in seconds; Post at rect × 0.78; status id from the CreateTweet response). Tested 2026-12-02 morning: same route (raw by SHA, hash decode → File first, then a separate attach call — the first 35-s wait found no fileInput, the second call attached it, Ready in ~3 s; Post at rect × 0.78; status id from the CreateTweet response; profile a[href$=/analytics] labels gave views of the last 4 posts).: `python3 scripts/race_snippet.py ...` prints JS that renders
  and encodes the same video inside the page (WebCodecs) into window.__wisRaceFile.
- **Telegram Web** can fetch it directly: `fetch('https://raw.githubusercontent.com/AlekDu11/whatif-invest/main/content/video/<slug>.mp4')`,
  File -> window.__wisNext + the patched HTMLInputElement.prototype.click from the Telegram task -> Attach -> "Photo or Video",
  caption with the KeyboardEvent/execCommand method (airy layout, bold headline + "In numbers"), click send.

## Queue (take the first unused line; mark it with the date when posted; add new ideas at the end)
- ✅ 2026-11-17 btc gold spy --since 2016-01 | Bitcoin vs gold vs S&P 500
- ✅ 2026-11-17 okb bnb cro | exchange tokens since launch
- ✅ 2026-11-18 btc eth sol | the big three L1s
- ✅ 2026-11-19 nvda amd intc | chip makers
- ✅ 2026-11-20 aapl msft googl | big tech classics
- ✅ 2026-11-21 spy qqq vt | ETF trio
- ✅ 2026-11-21 gold silver platinum | precious metals
- ✅ 2026-11-22 doge shib pepe | memecoins
- ✅ 2026-11-22 eth sol ada --since 2021-01 | "ETH killers" since the 2021 cycle
- ✅ 2026-11-23 tsla byd toyota | car makers
- ✅ 2026-11-23 link uni aave | DeFi blue chips
- ✅ 2026-11-24 btc nvda --since 2019-01 | Bitcoin vs Nvidia
- ✅ 2026-11-24 schd spy --since 2014-01 | dividends vs S&P 500
- ⏭ 2026-11-25 skipped (repeats okb bnb cro of 2026-11-17) bnb okb | exchange token duel
- ✅ 2026-11-25 xrp xlm hbar | payment coins
- ✅ 2026-11-25 meta nflx amzn | consumer tech
- ✅ 2026-11-26 btc spy wti (BTC data starts 2014-09, so since Sep 2014; WTI shows a text badge — no real logo for a commodity) | Bitcoin vs stocks vs oil
- ✅ 2026-11-26 jpm bac gs | US banks
- ✅ 2026-11-27 sol avax near | L1 challengers
- ✅ 2026-11-27 ko pep (since Jan 2000; --secs 14 to stay under 1.3 MB) | cola war
- ✅ 2026-11-28 btc eth --since 2017-08 | BTC vs ETH since ETH data start
- coffee cocoa sugar | breakfast commodities (2026-11-28: rendered, but all three show text badges — no real logos; skip until commodity logos exist)
- ✅ 2026-11-28 pltr crwd orcl (since Sep 2020; --secs 14) | software growth
- ✅ 2026-11-29 ltc bch etc (since Nov 2019) | old-school forks
- wheat corn soybeans | grains (2026-11-29: no real logos for grains — skipped like coffee cocoa sugar)
- ✅ 2026-11-29 ma v axp (since Mar 2008; --secs 14) | card networks
- xom cvx shel | oil majors (2026-12-02: rendered, but SHEL shows a wrong logo (black «F» hexagon) — skipped until the Shell logo is fixed)
- ✅ 2026-12-02 nvda tsm asml (since Jan 2000; --secs 14) | AI chip supply chain
- ✅ 2026-12-02 wmt cost tgt (since Jan 2000; --secs 14) | big-box retail
- ✅ 2026-12-02 sui apt sei (since Aug 2023; all three negative) | new L1s
- ✅ 2026-12-03 op pol mnt (arb not in market.json → Mantle; since Sep 2024; all three negative) | Ethereum L2s
- ✅ 2026-12-03 mcd sbux cmg (since Jan 2006; --secs 14) | fast food
- ✅ 2026-12-04 voo gld (VOO starts Sep 2010, so since Sep 2010; --secs 14) | stocks vs gold ETF
- ✅ 2026-12-04 dot atom kas (KAS starts Mar 2023, so since Mar 2023; all three negative) | interoperability vs proof-of-work
- ✅ 2026-12-05 (v3) lly pfe (since Jan 2000) | pharma duel
- ✅ 2026-12-05 (v3) brk-b spy (since Jan 2000) | Buffett vs the index
- copper silver gold | industrial vs precious metals (2026-12-06: no real logos for metals — skipped like coffee cocoa sugar)
- ✅ 2026-12-06 (v3) amd intc arm (ARM starts Sep 2023, so since Sep 2023) | CPU rivals
- btc gold --since 2014-09 | digital vs physical gold (2026-12-06: rendered in v3, gold shows an «XAU» text badge — no real logo; skipped until a gold logo exists)
- ✅ 2026-12-06 (v3) msft googl amzn (GOOGL starts Aug 2004, so since Aug 2004) | cloud giants
- ✅ 2026-12-07 (v3) doge shib bonk (BONK starts Dec 2023, so since Dec 2023; all three negative) | dog coins
- ✅ 2026-12-07 (v3) spy efa eem (EEM starts Apr 2003, so since Apr 2003; finale shows long fund names as tickers now) | US vs developed vs emerging ETFs
- ✅ 2026-12-08 (v3) xom cvx cop (BP in market.json is only London BP.L in pence — no FX in the race script — so ConocoPhillips instead; since Jan 2000) | oil majors (no Shell)
- ✅ 2026-12-08 (v3) jnj pfe mrk (since Jan 2000) | pharma trio
- ✅ 2026-12-09 (v3) bnb sol eth --since 2020-04 | smart-contract chains
- ✅ 2026-12-10 (v3) ko pep mnst (since Jan 2000) | drinks
- ✅ 2026-12-10 (v3) uber lyft (UBER starts May 2019, so since May 2019) | ride-hailing duel
- ✅ 2026-12-11 (v3) avax dot atom (DOT starts Aug 2020, so since Aug 2020; all three negative) | multichain L1s
- ✅ 2026-12-11 (v3) tsla nvda aapl --since 2010-07 | Mag 7 trio
- ✅ 2026-12-12 (v3) mstr btc --since 2020-08 (MSTR +21.5% → $9,354 vs BTC +21.0% → $9,317, a photo finish) | Saylor's company vs his coin
- ✅ 2026-12-12 (v3) coin hood | trading apps duel
- ✅ 2026-12-13 (v3) v pypl --since 2015-07 (V +181.0% → $38,778 vs PYPL −19.0% → $11,179) | payments: old guard vs fintech
- ✅ 2026-12-13 (v3) nflx dis (NFLX starts May 2002, so since May 2002; NFLX +8,554.8% → $2,561,808 vs DIS +231.8% → $98,215) | streaming wars
- ✅ 2026-12-14 (v3) hd low | home improvement duel
- ✅ 2026-12-14 (v3) nvda avgo --since 2009-08 (NVDA +14,241.6% → $2,997,400 vs AVGO +5,606.4% → $1,192,642) | AI chip duel
- ✅ 2026-12-15 (v3) xrp ada (both start Nov 2017; XRP +51.6% → $16,680 vs ADA −22.5% → $8,529) | 2017 alt rivals
- eth sol --since 2020-04 | ETH vs SOL
- gs ms | Wall Street duel
- abnb bkng --since 2020-12 | travel booking duel
- nke lulu --since 2007-07 | sportswear duel
- pdd amzn --since 2018-07 | Temu owner vs Amazon
- meta googl --since 2012-06 | ad giants duel
- ups fdx | delivery duel
- crm orcl --since 2004-07 | enterprise software duel
- t vz | US telecom duel
- ltc doge --since 2017-12 | OG coins duel
- shop amzn --since 2015-06 | Shopify vs Amazon
- mcd yum | fast food duel
- cat de | heavy machinery duel
- ba lmt | aerospace duel
- pg cl | household staples duel
- hon ge | industrial conglomerates duel
- nvda amd | GPU rivals (head-to-head)

## Log
| date | ids | X URL | Telegram | views |
|---|---|---|---|---|
| 2026-11-17 | btc gold spy (since 2016-01) | https://x.com/WhatIfStack/status/2122690567314292871 | msg 1474 | X 18 · TG 101 (2026-11-27 18:45) |
| 2026-11-17 | okb bnb cro (since 2020-02) | https://x.com/WhatIfStack/status/2122729649189044275 | msg 1475 | X 19 · TG 152 (2026-11-27 18:45) |
| 2026-11-18 | btc eth sol (since 2020-04) | https://x.com/WhatIfStack/status/2123077127801298975 | msg 1479 | X 16 · TG 1.2K (2026-11-27 18:45) |
| 2026-11-19 | nvda amd intc (since 2000-01) | https://x.com/WhatIfStack/status/2123439207024910576 | msg 1483 | X 13 · TG 1.4K (2026-11-27 18:45) |
| 2026-11-20 18:35 | aapl msft googl (since 2004-08) | https://x.com/WhatIfStack/status/2123801362022707579 | msg 1488 | X 12 (2026-12-02 02:25) · TG 1.5K (2026-11-27 18:45) |
| 2026-11-21 11:30 | spy qqq vt (since 2008-06) | https://x.com/WhatIfStack/status/2124072647394750506 | — | X 26 (2026-12-02 02:25) |
| 2026-11-21 18:30 | gold silver platinum (since 2000-08) | https://x.com/WhatIfStack/status/2124163264862884319 | msg 1493 | X 13 (2026-12-02 02:25) · TG 1.4K (2026-11-27 18:45) |
| 2026-11-22 11:30 | doge shib pepe (since 2023-05) | https://x.com/WhatIfStack/status/2124435401335042107 | — | X 46 (2026-12-02 02:25) |
| 2026-11-22 17:35 | eth sol ada (since 2021-01) | https://x.com/WhatIfStack/status/2124525885826990369 | msg 1496 | X 15 (2026-12-02 02:25) · TG 981 (2026-11-27 18:45) |
| 2026-11-23 11:32 | tsla byd toyota (since 2010-06) | https://x.com/WhatIfStack/status/2124798172388020641 | — | X 19 (2026-12-02 02:25) |
| 2026-11-23 18:30 | link uni aave (since 2020-10) | https://x.com/WhatIfStack/status/2124888140607320551 | msg 1500 | X 21 (2026-12-02 02:25) · TG 685 (2026-11-27 18:45) |
| 2026-11-24 11:29 | btc nvda (since 2019-01) | https://x.com/WhatIfStack/status/2125159914225992139 | — | X 13 (2026-12-06 11:35) |
| 2026-11-24 18:30 | schd spy (since 2014-01) | https://x.com/WhatIfStack/status/2125250410118361290 | msg 1504 | X 25 (2026-12-06 11:35) · TG 418 (2026-11-27 18:45) |
| 2026-11-25 11:36 | xrp xlm hbar (since 2019-09) | https://x.com/WhatIfStack/status/2125522302678815122 | — | X 23 (2026-12-06 11:35) |
| 2026-11-25 18:33 | meta nflx amzn (since May 2012) | https://x.com/WhatIfStack/status/2125612912735920536 | msg 1508 | X 15 (2026-12-06 11:35) · TG 267 (2026-11-27 18:45) |
| 2026-11-26 11:30 | btc spy wti (since 2014-09) | https://x.com/WhatIfStack/status/2125884916575748434 | — | X 26 (2026-12-06 17:35) |
| 2026-11-26 18:33 | jpm bac gs (since 2000-01) | https://x.com/WhatIfStack/status/2125975547045896350 | msg 1511 | X 28 (2026-12-06 17:35) · TG 122 (2026-11-29 17:40) |
| 2026-11-27 11:29 | sol avax near (since 2020-10) | https://x.com/WhatIfStack/status/2126247126342500665 | — | X 19 (2026-12-06 17:35) |
| 2026-11-27 18:38 | ko pep (since 2000-01) | https://x.com/WhatIfStack/status/2126337965001707852 | msg 1514 | X 27 (2026-12-06 17:35) · TG 66 (2026-11-29 17:40) |
| 2026-11-28 11:31 | btc eth (since 2017-08) | https://x.com/WhatIfStack/status/2126609507136540678 | — | X 30 (2026-12-06 17:35) |
| 2026-11-28 18:30 | pltr crwd orcl (since 2020-09) | https://x.com/WhatIfStack/status/2126700303562977735 | msg 1517 | X 30 (2026-12-06 17:35) · TG 46 (2026-12-04 15:35) |
| 2026-11-29 11:30 | ltc bch etc (since 2019-11) | https://x.com/WhatIfStack/status/2126971935573614703 | — | X 45 (2026-12-06 17:35) |
| 2026-11-29 17:31 | ma v axp (since 2008-03) | https://x.com/WhatIfStack/status/2127062575724548276 | msg 1520 | X 28 (2026-12-06 17:35) · TG 39 (2026-12-04 15:35) |
| 2026-12-02 02:23 | nvda tsm asml (since 2000-01) | https://x.com/WhatIfStack/status/2127921547281383427 | — | X 24 (2026-12-06 17:35) |
| 2026-12-02 11:30 | wmt cost tgt (since 2000-01) | https://x.com/WhatIfStack/status/2128059283073868112 | — | X 11 (2026-12-06 17:35) |
| 2026-12-02 17:30 | sui apt sei (since 2023-08) | https://x.com/WhatIfStack/status/2128149728965632374 | msg 1524 | X 13 (2026-12-06 17:35) · TG 24 (2026-12-04 15:35) |
| 2026-12-03 16:23 | op pol mnt (since 2024-09) | https://x.com/WhatIfStack/status/2128495430527037784 | — | X 7 (2026-12-06 17:35) |
| 2026-12-03 17:31 | mcd sbux cmg (since 2006-01) | https://x.com/WhatIfStack/status/2128512382251241794 | msg 1528 | X 12 (2026-12-06 17:35) · TG 26 (2026-12-05 17:35) |
| 2026-12-04 11:32 | voo gld (since 2010-09) | https://x.com/WhatIfStack/status/2128784410870964730 | — | X 23 (2026-12-10 17:35) |
| 2026-12-04 15:29 | dot atom kas (since 2023-03) | https://x.com/WhatIfStack/status/2128874350073798889 | msg 1531 | X 34 · TG 31 (2026-12-10 17:35) |
| 2026-12-05 11:30 | lly pfe (since 2000-01) v3 | https://x.com/WhatIfStack/status/2129146287564148818 | — | X 41 (2026-12-11 11:35) |
| 2026-12-05 17:29 | brk-b spy (since 2000-01) v3 | https://x.com/WhatIfStack/status/2129236757887815700 | msg 1534 | X 32 (2026-12-13 18:35) |
| 2026-12-06 11:30 | amd intc arm (since 2023-09) v3 | https://x.com/WhatIfStack/status/2129508748343627954 | — | X 64 (2026-12-13 18:35) |
| 2026-12-06 17:30 | msft googl amzn (since 2004-08) v3 | https://x.com/WhatIfStack/status/2129599215106220444 | msg 1537 | X 41 (2026-12-13 18:35) · TG 30 (TG 2026-12-13 12:35) |
| 2026-12-06 18:55 | msft googl amzn — TikTok + Facebook test | https://www.tiktok.com/@whatifstack/video/7716220336404286740 | FB reel (Arti Trader) | TikTok 115 (2026-12-10 11:35) |
| 2026-12-07 11:30 | doge shib bonk (since 2023-12) v3 | https://x.com/WhatIfStack/status/2129871187614605659 | — | TikTok https://www.tiktok.com/@whatifstack/video/7716492783204240661 · FB https://www.facebook.com/reel/1443466691203597 · YT https://youtube.com/shorts/VMcjNS-MyNw (IG signed out) | X 81 (2026-12-13 18:35) |
| 2026-12-07 17:29 | spy efa eem (since 2003-04) v3 | https://x.com/WhatIfStack/status/2129961564937884062 | msg 1540 | TikTok https://www.tiktok.com/@whatifstack/video/7716585153832783124 · FB https://www.facebook.com/reel/1258756339996295 · YT https://youtube.com/shorts/gKTkr6wvItc (IG signed out) | X 64 (2026-12-13 18:35) · TG 34 (TG 2026-12-13 12:35) |
| 2026-12-08 11:31 | xom cvx cop (since 2000-01) v3 | https://x.com/WhatIfStack/status/2130233741406802361 | — | TikTok https://www.tiktok.com/@whatifstack/video/7716863760790605077 · FB https://www.facebook.com/reel/1487054793377916 · YT https://youtube.com/shorts/KSSrByYySM0 (IG signed out) | X 35 (2026-12-13 18:35) |
| 2026-12-08 17:31 | jnj pfe mrk (since 2000-01) v3 | https://x.com/WhatIfStack/status/2130324223549919380 | msg 1544 | TikTok https://www.tiktok.com/@whatifstack/video/7716956404602670357 · FB https://www.facebook.com/reel/1492201432867044 · YT https://youtube.com/shorts/B8Z0Bjl5P3I (IG signed out) | X 50 · TikTok 0 (privacy «Тільки я») (2026-12-13 18:35) · TG 34 (TG 2026-12-13 12:35) |
| 2026-12-09 11:29 | bnb sol eth (since 2020-04) v3 | https://x.com/WhatIfStack/status/2130595652098986252 | — | TikTok https://www.tiktok.com/@whatifstack/video/7717234329822285062 · FB https://www.facebook.com/reel/1560883689213120 · YT https://youtube.com/shorts/znOf-OdPYxg (IG signed out) | X 32 (2026-12-13 18:35) · TikTok 111 (TikTok 2026-12-13 12:35) |
| 2026-12-10 11:30 | ko pep mnst (since 2000-01) v3 | https://x.com/WhatIfStack/status/2130958254146527704 | — | TikTok https://www.tiktok.com/@whatifstack/video/7717605687332736276 · FB https://www.facebook.com/reel/1398331198886959 · YT https://youtube.com/shorts/mxX_eXKnceU (IG signed out) | X 21 (2026-12-14 18:40) |
| 2026-12-10 17:29 | uber lyft (since 2019-05) v3 | https://x.com/WhatIfStack/status/2131048669319495826 | msg 1549 | TikTok https://www.tiktok.com/@whatifstack/video/7717698255458454805 · FB https://www.facebook.com/reel/1136442332494785 · YT https://youtube.com/shorts/82YKAxsJXUQ (IG signed out) | X 49 · TG 26 · TikTok 105 (2026-12-14 18:40) |
| 2026-12-11 11:29 | avax dot atom (since 2020-08) v3 | https://x.com/WhatIfStack/status/2131320502173978737 | — | TikTok https://www.tiktok.com/@whatifstack/video/7717976607922670868 · FB https://www.facebook.com/reel/4532237750347637 · YT https://youtube.com/shorts/TP4SxA9Wyqg (IG signed out) | X 64 · TikTok 97 (2026-12-14 18:40) |
| 2026-12-11 17:29 | tsla nvda aapl (since 2010-07) v3 | https://x.com/WhatIfStack/status/2131411077401391468 | msg 1552 | TikTok https://www.tiktok.com/@whatifstack/video/7718069440671157556 · FB https://www.facebook.com/reel/1937487590744336 · YT https://youtube.com/shorts/1GADIzMgwwM (IG signed out) | X 39 · TG 20 · TikTok 110 (2026-12-14 18:40) |
| 2026-12-12 11:29 | mstr btc (since 2020-08) v3 | https://x.com/WhatIfStack/status/2131682892069691876 | — | TikTok https://www.tiktok.com/@whatifstack/video/7718347644522777877 · FB https://www.facebook.com/reel/30062376150033114 · YT https://youtube.com/shorts/NSEszgcNtmw (IG signed out) | X 50 · TikTok 101 (2026-12-14 18:40) |
| 2026-12-12 17:29 | coin hood (since 2021-07) v3 | https://x.com/WhatIfStack/status/2131773442118553666 | msg 1555 | TikTok https://www.tiktok.com/@whatifstack/video/7718440339190811924 · FB https://www.facebook.com/reel/1854976272321507 · YT https://youtube.com/shorts/uSYurQ0e_LM (IG signed out) | X 33 · TG 19 · TikTok 90 (2026-12-15 12:40) |
| 2026-12-13 12:29 | v pypl (since 2015-07) v3 | https://x.com/WhatIfStack/status/2132045293789250036 | — | TikTok https://www.tiktok.com/@whatifstack/video/7718718763679468820 · FB https://www.facebook.com/reel/1852296586012695 · YT https://youtube.com/shorts/xYWkYh0xSPk (IG signed out) | X 108 · TikTok 105 (2026-12-15 12:40) |
| 2026-12-13 18:30 | nflx dis (since 2002-05) v3 | https://x.com/WhatIfStack/status/2132135997743960459 | msg 1558 | TikTok https://www.tiktok.com/@whatifstack/video/7718811842247691541 · FB https://www.facebook.com/reel/1180588201150666 · YT https://youtube.com/shorts/zI2W1KV9KWE (IG signed out) | X 29 · TG 25 · TikTok 103 (2026-12-15 12:40) |
| 2026-12-14 12:30 | hd low (since 2000-01) v3 | https://x.com/WhatIfStack/status/2132407914618863887 | — | TikTok https://www.tiktok.com/@whatifstack/video/7719090064008973588 · FB https://www.facebook.com/reel/2393323104801515 · YT https://youtube.com/shorts/HKPDxanvzjU (IG signed out) | X 35 · TikTok 84 (2026-12-15 12:40) |
| 2026-12-14 18:30 | nvda avgo (since 2009-08) v3 | https://x.com/WhatIfStack/status/2132498330622312897 | msg 1561 | TikTok https://www.tiktok.com/@whatifstack/video/7719182699793042709 · FB https://www.facebook.com/reel/2352753245458717 · YT https://youtube.com/shorts/ch5QWw7gELs (IG signed out) | X 35 · TikTok 132 (2026-12-15 12:40) |
| 2026-12-15 12:31 | xrp ada (since 2017-11) v3 | https://x.com/WhatIfStack/status/2132770538170769526 | — | TikTok https://www.tiktok.com/@whatifstack/video/7719461593393974549 · FB https://www.facebook.com/reel/1744031063915463 · YT https://youtube.com/shorts/RbQVHumJY8A (IG signed out) | |
