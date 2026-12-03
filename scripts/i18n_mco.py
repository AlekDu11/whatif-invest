# «Price of A at the market cap of B» (owner 2026-12-02; marketcapof-style) — hub /market-cap-of/ (20 languages) + pair pages
# /market-cap-of/<a>/<b>/ (MCO_LANGS). Keys: nav, h1, title, d, lead, price, mc, sup, x, peak, hub_h1, hub_lead, a, b, more, note, go
MCO = {
 'en': dict(nav='Market cap of', h1='{a} price at the market cap of {b}', title='{a} ({ta}) price if it had {b}\'s market cap', d='What one {ta} would cost if {a} were worth as much as {b}: live price, the multiple it needs and the price at {b}\'s peak.',
            lead='If {a} were worth as much as {b}, one {ta} would cost {p} — {x} today\'s price.', price='Price now', mc='Market cap', sup='Supply', x='Needed', peak='At {b}\'s record market cap',
            hub_h1='Price at the market cap of…', hub_lead='Pick any coin or stock and see what it would cost if it were as big as another one — with live prices.', a='Asset', b='with the market cap of', more='Popular comparisons', note='Market cap = price × number of coins or shares. We keep {a}\'s current supply. A thought experiment, not a forecast.', go='Show'),
 'uk': dict(nav='Капіталізація як у', h1='Ціна {a} при капіталізації {b}', title='Ціна {a} ({ta}), якби капіталізація була як у {b}', d='Скільки коштував би один {ta}, якби {a} був вартий стільки ж, як {b}: жива ціна, у скільки разів треба вирости і ціна на піку {b}.',
            lead='Якби {a} коштував стільки ж, як {b}, один {ta} коштував би {p} — це {x} від сьогоднішньої ціни.', price='Ціна зараз', mc='Капіталізація', sup='Кількість', x='Треба', peak='При рекордній капіталізації {b}',
            hub_h1='Ціна при капіталізації…', hub_lead='Оберіть будь-яку монету чи акцію і подивіться, скільки б вона коштувала, якби була такою ж великою, як інша, — з живими цінами.', a='Актив', b='з капіталізацією як у', more='Популярні порівняння', note='Капіталізація = ціна × кількість монет чи акцій. Кількість {a} беремо поточну. Це уявний експеримент, а не прогноз.', go='Показати'),
 'ru': dict(nav='Капитализация как у', h1='Цена {a} при капитализации {b}', title='Цена {a} ({ta}), если бы капитализация была как у {b}', d='Сколько стоил бы один {ta}, если бы {a} стоил столько же, сколько {b}: живая цена, во сколько раз нужно вырасти и цена на пике {b}.',
            lead='Если бы {a} стоил столько же, сколько {b}, один {ta} стоил бы {p} — это {x} от сегодняшней цены.', price='Цена сейчас', mc='Капитализация', sup='Количество', x='Нужно', peak='При рекордной капитализации {b}',
            hub_h1='Цена при капитализации…', hub_lead='Выберите любую монету или акцию и посмотрите, сколько бы она стоила, будь она такой же большой, как другая, — с живыми ценами.', a='Актив', b='с капитализацией как у', more='Популярные сравнения', note='Капитализация = цена × количество монет или акций. Количество {a} берём текущее. Это мысленный эксперимент, а не прогноз.', go='Показать'),
 'es': dict(nav='Capitalización de', h1='Precio de {a} con la capitalización de {b}', title='Precio de {a} ({ta}) si tuviera la capitalización de {b}', d='Cuánto costaría un {ta} si {a} valiera lo mismo que {b}: precio en vivo, cuántas veces debe subir y el precio en el máximo de {b}.',
            lead='Si {a} valiera lo mismo que {b}, un {ta} costaría {p}: {x} el precio de hoy.', price='Precio actual', mc='Capitalización', sup='Oferta', x='Necesita', peak='Con la capitalización récord de {b}',
            hub_h1='Precio con la capitalización de…', hub_lead='Elige cualquier cripto o acción y mira cuánto costaría si fuera tan grande como otra, con precios en vivo.', a='Activo', b='con la capitalización de', more='Comparaciones populares', note='Capitalización = precio × número de monedas o acciones. Mantenemos la oferta actual de {a}. Es un experimento mental, no una previsión.', go='Ver'),
 'pt': dict(nav='Capitalização de', h1='Preço de {a} com a capitalização de {b}', title='Preço de {a} ({ta}) se tivesse a capitalização de {b}', d='Quanto custaria um {ta} se {a} valesse o mesmo que {b}: preço ao vivo, quantas vezes precisa subir e o preço no pico de {b}.',
            lead='Se {a} valesse o mesmo que {b}, um {ta} custaria {p} — {x} o preço de hoje.', price='Preço agora', mc='Capitalização', sup='Oferta', x='Precisa', peak='Na capitalização recorde de {b}',
            hub_h1='Preço com a capitalização de…', hub_lead='Escolha qualquer cripto ou ação e veja quanto custaria se fosse tão grande quanto outra, com preços ao vivo.', a='Ativo', b='com a capitalização de', more='Comparações populares', note='Capitalização = preço × número de moedas ou ações. Mantemos a oferta atual de {a}. É um exercício, não uma previsão.', go='Ver'),
 'de': dict(nav='Marktwert wie', h1='{a}-Kurs bei der Marktkapitalisierung von {b}', title='{a} ({ta}) Kurs mit der Marktkapitalisierung von {b}', d='Was ein {ta} kosten würde, wenn {a} so viel wert wäre wie {b}: Live-Kurs, nötiger Faktor und der Kurs beim Höchststand von {b}.',
            lead='Wäre {a} so viel wert wie {b}, würde ein {ta} {p} kosten — {x} des heutigen Kurses.', price='Kurs jetzt', mc='Marktkapitalisierung', sup='Menge', x='Nötig', peak='Beim Rekord-Marktwert von {b}',
            hub_h1='Kurs bei der Marktkapitalisierung von…', hub_lead='Wähle einen Coin oder eine Aktie und sieh, was er kosten würde, wenn er so groß wäre wie ein anderer – mit Live-Kursen.', a='Wert', b='mit dem Marktwert von', more='Beliebte Vergleiche', note='Marktkapitalisierung = Kurs × Anzahl Coins oder Aktien. Wir behalten die aktuelle Menge von {a}. Ein Gedankenspiel, keine Prognose.', go='Zeigen'),
 'tr': dict(nav='Piyasa değeri', h1='{b} piyasa değerinde {a} fiyatı', title='{a} ({ta}) fiyatı, {b} piyasa değerine sahip olsaydı', d='{a}, {b} kadar değerli olsaydı bir {ta} kaç olurdu: canlı fiyat, gereken kat ve {b} zirvesindeki fiyat.',
            lead='{a}, {b} kadar değerli olsaydı bir {ta} {p} olurdu — bugünkü fiyatın {x} katı.', price='Şu anki fiyat', mc='Piyasa değeri', sup='Arz', x='Gereken', peak='{b} rekor piyasa değerinde',
            hub_h1='Şunun piyasa değerinde fiyat…', hub_lead='Herhangi bir coin ya da hisseyi seçin; başka biri kadar büyük olsaydı kaç olurdu, canlı fiyatlarla görün.', a='Varlık', b='şunun piyasa değeriyle', more='Popüler karşılaştırmalar', note='Piyasa değeri = fiyat × coin veya hisse sayısı. {a} için bugünkü arzı kullanırız. Bu bir düşünce deneyidir, tahmin değildir.', go='Göster'),
 'ja': dict(nav='時価総額なら', h1='{b}の時価総額なら{a}の価格は', title='{a}（{ta}）が{b}の時価総額になったら価格はいくら', d='{a}が{b}と同じ価値になったら1{ta}はいくらか：リアルタイム価格、必要な倍率、{b}の最高時価総額での価格。',
            lead='{a}が{b}と同じ価値なら、1 {ta}は{p}、今日の価格の{x}です。', price='現在の価格', mc='時価総額', sup='供給量', x='必要な倍率', peak='{b}の過去最高の時価総額なら',
            hub_h1='○○の時価総額なら価格は…', hub_lead='好きなコインや株を選んで、別の銘柄と同じ規模になったらいくらになるかをリアルタイム価格で確認できます。', a='銘柄', b='時価総額の基準', more='人気の比較', note='時価総額＝価格×コインまたは株式の数。{a}の供給量は現在の値を使います。予測ではなく思考実験です。', go='表示'),
 'hi': dict(nav='मार्केट कैप पर', h1='{b} के मार्केट कैप पर {a} की कीमत', title='{a} ({ta}) की कीमत अगर उसका मार्केट कैप {b} जितना हो', d='अगर {a} की कीमत {b} जितनी हो तो एक {ta} कितने का होगा: लाइव कीमत, कितने गुना बढ़ना होगा और {b} के शिखर पर कीमत।',
            lead='अगर {a} की कुल कीमत {b} जितनी हो, तो एक {ta} {p} का होगा — आज की कीमत का {x}।', price='अभी कीमत', mc='मार्केट कैप', sup='सप्लाई', x='ज़रूरी', peak='{b} के रिकॉर्ड मार्केट कैप पर',
            hub_h1='इसके मार्केट कैप पर कीमत…', hub_lead='कोई भी कॉइन या शेयर चुनें और देखें कि अगर वह किसी दूसरे जितना बड़ा हो तो कितने का होगा — लाइव कीमतों के साथ।', a='एसेट', b='इसके मार्केट कैप के साथ', more='लोकप्रिय तुलनाएँ', note='मार्केट कैप = कीमत × कॉइन या शेयरों की संख्या। {a} की मौजूदा सप्लाई ली गई है। यह अनुमान नहीं, सिर्फ़ एक सोच-प्रयोग है।', go='दिखाएँ'),
}
MCO_LANGS = list(MCO)
_HUB = {  # hub only (other languages)
 'fr': ('Capitalisation de', 'Prix avec la capitalisation de…', 'Choisissez une crypto ou une action et voyez combien elle coûterait si elle était aussi grande qu\'une autre, avec des prix en direct.', 'Actif', 'avec la capitalisation de', 'Capitalisation = prix × nombre de jetons ou d\'actions. On garde l\'offre actuelle. Une expérience de pensée, pas une prévision.', 'Afficher'),
 'it': ('Capitalizzazione di', 'Prezzo con la capitalizzazione di…', 'Scegli una cripto o un\'azione e guarda quanto costerebbe se fosse grande quanto un\'altra, con prezzi live.', 'Asset', 'con la capitalizzazione di', 'Capitalizzazione = prezzo × numero di monete o azioni. Teniamo l\'offerta attuale. Un esperimento mentale, non una previsione.', 'Mostra'),
 'pl': ('Kapitalizacja jak', 'Cena przy kapitalizacji…', 'Wybierz dowolną kryptowalutę lub akcję i zobacz, ile by kosztowała, gdyby była tak duża jak inna — z cenami na żywo.', 'Aktywo', 'z kapitalizacją jak', 'Kapitalizacja = cena × liczba monet lub akcji. Bierzemy obecną podaż. To eksperyment myślowy, nie prognoza.', 'Pokaż'),
 'nl': ('Marktwaarde van', 'Koers bij de marktwaarde van…', 'Kies een munt of aandeel en zie wat het zou kosten als het zo groot was als een ander, met live koersen.', 'Asset', 'met de marktwaarde van', 'Marktwaarde = koers × aantal munten of aandelen. We houden het huidige aanbod aan. Een gedachte-experiment, geen voorspelling.', 'Toon'),
 'id': ('Kapitalisasi seperti', 'Harga pada kapitalisasi…', 'Pilih koin atau saham apa saja dan lihat harganya jika sebesar aset lain, dengan harga langsung.', 'Aset', 'dengan kapitalisasi', 'Kapitalisasi = harga × jumlah koin atau saham. Kami memakai pasokan saat ini. Ini eksperimen pikiran, bukan ramalan.', 'Tampilkan'),
 'vi': ('Vốn hóa như', 'Giá khi có vốn hóa của…', 'Chọn bất kỳ coin hay cổ phiếu nào và xem giá sẽ là bao nhiêu nếu nó lớn như một tài sản khác, với giá trực tiếp.', 'Tài sản', 'với vốn hóa của', 'Vốn hóa = giá × số lượng coin hoặc cổ phiếu. Chúng tôi giữ nguồn cung hiện tại. Đây là thí nghiệm tư duy, không phải dự báo.', 'Xem'),
 'th': ('มูลค่าตลาดเท่า', 'ราคาที่มูลค่าตลาดเท่ากับ…', 'เลือกเหรียญหรือหุ้นใดก็ได้ แล้วดูว่าจะมีราคาเท่าไรถ้าใหญ่เท่าอีกตัว พร้อมราคาสด', 'สินทรัพย์', 'ด้วยมูลค่าตลาดของ', 'มูลค่าตลาด = ราคา × จำนวนเหรียญหรือหุ้น เราใช้อุปทานปัจจุบัน เป็นการทดลองทางความคิด ไม่ใช่การคาดการณ์', 'แสดง'),
 'ko': ('시가총액이 같다면', '시가총액이 …와 같다면 가격은', '코인이나 주식을 골라 다른 자산만큼 커지면 가격이 얼마일지 실시간 가격으로 확인하세요.', '자산', '시가총액 기준', '시가총액 = 가격 × 코인 또는 주식 수. 현재 공급량을 그대로 둡니다. 예측이 아닌 사고 실험입니다.', '보기'),
 'zh': ('按市值换算', '按…的市值计算价格', '选择任意币种或股票，看看如果它和另一个一样大，价格会是多少——实时价格。', '资产', '按以下市值', '市值 = 价格 × 币或股票数量。保持当前供应量不变。这是思想实验，不是预测。', '显示'),
 'ar': ('بقيمة سوقية مثل', 'السعر بالقيمة السوقية لـ…', 'اختر أي عملة أو سهم وشاهد كم سيكون سعره لو كان بحجم أصل آخر، بأسعار مباشرة.', 'الأصل', 'بالقيمة السوقية لـ', 'القيمة السوقية = السعر × عدد العملات أو الأسهم. نُبقي على المعروض الحالي. تجربة ذهنية وليست توقعًا.', 'عرض'),
 'fil': ('Market cap ng', 'Presyo sa market cap ng…', 'Pumili ng anumang coin o stock at tingnan kung magkano ito kung kasinlaki ng iba — may live na presyo.', 'Asset', 'na may market cap ng', 'Market cap = presyo × dami ng coin o share. Pinapanatili namin ang kasalukuyang supply. Isang ehersisyo, hindi hula.', 'Ipakita'),
}
for _l, (_n, _h, _ld, _a, _b, _no, _g) in _HUB.items():
    MCO[_l] = dict(MCO['en'], nav=_n, hub_h1=_h, hub_lead=_ld, a=_a, b=_b, note=_no, go=_g, more=MCO['en']['more'])

# Asset pages (owner 2026-12-03): under the description, «what if A were as big as …» — live lines linking to the pair pages.
# MCOA[lang] = (heading, link to the hub); the line itself is MCO[lang]['lead'] (hub-only languages get their own lead below).
MCOA = {
    'en': ('What if {a} were as big as…', 'Compare with any asset'),
    'uk': ('А якби {a} був таким великим, як…', 'Порівняти з будь-яким активом'),
    'ru': ('А если бы {a} был таким же большим, как…', 'Сравнить с любым активом'),
    'es': ('¿Y si {a} fuera tan grande como…?', 'Comparar con cualquier activo'),
    'pt': ('E se {a} fosse tão grande quanto…', 'Comparar com qualquer ativo'),
    'de': ('Was wäre, wenn {a} so groß wäre wie…', 'Mit jedem Wert vergleichen'),
    'tr': ('{a} şu kadar büyük olsaydı…', 'Herhangi bir varlıkla karşılaştır'),
    'ja': ('もし{a}が…と同じ規模なら', '好きな銘柄と比べる'),
    'hi': ('अगर {a} इतना बड़ा होता…', 'किसी भी एसेट से तुलना करें'),
    'fr': ('Et si {a} était aussi gros que…', 'Comparer avec n\'importe quel actif'),
    'it': ('E se {a} fosse grande quanto…', 'Confronta con qualsiasi asset'),
    'pl': ('A gdyby {a} był tak duży jak…', 'Porównaj z dowolnym aktywem'),
    'nl': ('Wat als {a} zo groot was als…', 'Vergelijk met elke asset'),
    'id': ('Bagaimana jika {a} sebesar…', 'Bandingkan dengan aset apa pun'),
    'vi': ('Nếu {a} lớn như…', 'So sánh với bất kỳ tài sản nào'),
    'th': ('ถ้า {a} ใหญ่เท่ากับ…', 'เปรียบเทียบกับสินทรัพย์ใดก็ได้'),
    'ko': ('{a}가 …만큼 크다면', '어떤 자산과도 비교하기'),
    'zh': ('如果{a}和……一样大', '与任意资产比较'),
    'ar': ('ماذا لو كان {a} بحجم…', 'قارن بأي أصل'),
    'fil': ('Paano kung kasinglaki ng… ang {a}', 'Ikumpara sa kahit anong asset'),
}
_LEAD = {
    'fr': 'Si {a} valait autant que {b}, un {ta} coûterait {p}, soit {x} le prix actuel.',
    'it': 'Se {a} valesse quanto {b}, un {ta} costerebbe {p}, cioè {x} il prezzo di oggi.',
    'pl': 'Gdyby {a} był wart tyle co {b}, jeden {ta} kosztowałby {p} — to {x} dzisiejszej ceny.',
    'nl': 'Als {a} evenveel waard was als {b}, zou één {ta} {p} kosten — {x} de koers van vandaag.',
    'id': 'Jika {a} bernilai sama dengan {b}, satu {ta} akan seharga {p} — {x} dari harga hari ini.',
    'vi': 'Nếu {a} có giá trị bằng {b}, một {ta} sẽ có giá {p}, tức {x} so với giá hôm nay.',
    'th': 'ถ้า {a} มีมูลค่าเท่ากับ {b} ราคา 1 {ta} จะเป็น {p} หรือ {x} ของราคาวันนี้',
    'ko': '{a}의 가치가 {b}와 같다면 1 {ta}의 가격은 {p}, 오늘 가격의 {x}입니다.',
    'zh': '如果{a}的市值和{b}一样，1 {ta}将值{p}，是今天价格的{x}。',
    'ar': 'لو كانت قيمة {a} مثل {b}، لكان سعر {ta} واحد {p}، أي {x} من سعر اليوم.',
    'fil': 'Kung kasinghalaga ng {b} ang {a}, ang isang {ta} ay nagkakahalaga ng {p} — {x} ng presyo ngayon.',
}
for _l, _v in _LEAD.items():
    MCO[_l]['lead'] = _v

# Asset-page lines v2 (owner 2026-12-04): «if A's market cap were B's, 1 A would cost P — +X% from today» (two lines, big numbers)
MCOC = {
    'en': "If {a} had {b}'s market cap, 1 {ta} would cost {p} — {x} from today's price.",
    'uk': 'Якби капіталізація {a} дорівнювала капіталізації {b}, 1 {ta} коштував би {p} — це {x} до сьогоднішньої ціни.',
    'ru': 'Если бы капитализация {a} сравнялась с капитализацией {b}, 1 {ta} стоил бы {p} — это {x} к сегодняшней цене.',
    'es': 'Si la capitalización de {a} igualara la de {b}, 1 {ta} costaría {p}: {x} sobre el precio actual.',
    'pt': 'Se a capitalização de {a} fosse igual à de {b}, 1 {ta} custaria {p} — {x} sobre o preço de hoje.',
    'de': 'Hätte {a} die Marktkapitalisierung von {b}, würde 1 {ta} {p} kosten – {x} gegenüber heute.',
    'fr': "Si la capitalisation de {a} égalait celle de {b}, 1 {ta} vaudrait {p}, soit {x} par rapport à aujourd'hui.",
    'it': 'Se la capitalizzazione di {a} fosse pari a quella di {b}, 1 {ta} costerebbe {p}: {x} rispetto a oggi.',
    'pl': 'Gdyby kapitalizacja {a} równała się kapitalizacji {b}, 1 {ta} kosztowałby {p} — to {x} względem dzisiejszej ceny.',
    'tr': '{a} piyasa değeri {b} kadar olsaydı, 1 {ta} {p} olurdu — bugünkü fiyata göre {x}.',
    'nl': 'Als de marktwaarde van {a} gelijk was aan die van {b}, kostte 1 {ta} {p} — {x} ten opzichte van vandaag.',
    'id': 'Jika kapitalisasi pasar {a} sama dengan {b}, 1 {ta} akan seharga {p} — {x} dari harga hari ini.',
    'vi': 'Nếu vốn hóa của {a} bằng {b}, 1 {ta} sẽ có giá {p}, tức {x} so với giá hôm nay.',
    'th': 'ถ้ามูลค่าตลาดของ {a} เท่ากับ {b} ราคา 1 {ta} จะเป็น {p} หรือ {x} จากราคาวันนี้',
    'hi': 'अगर {a} का मार्केट कैप {b} जितना होता, तो 1 {ta} की कीमत {p} होती — आज की कीमत से {x}।',
    'ja': '{a}の時価総額が{b}と同じなら、1 {ta}は{p}、今日の価格から{x}です。',
    'ko': '{a}의 시가총액이 {b}와 같다면 1 {ta}의 가격은 {p}, 오늘 가격 대비 {x}입니다.',
    'zh': '如果{a}的市值与{b}相同，1 {ta}将值{p}，较今天的价格{x}。',
    'ar': 'لو كانت القيمة السوقية لـ{a} مثل {b}، لكان سعر 1 {ta} هو {p}، أي {x} عن سعر اليوم.',
    'fil': 'Kung kasinlaki ng market cap ng {b} ang sa {a}, ang 1 {ta} ay nagkakahalaga ng {p} — {x} mula sa presyo ngayon.',
}
