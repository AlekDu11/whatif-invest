# «About» card next to the chart (owner 2026-11-28: alive, with scales and link icons): 1-year range, low, high, share of max supply issued, distance to the record
_K = ['rng', 'lo', 'hi', 'issued', 'torec']
_T = {
    'en': ['1-year range', 'Low', 'High', '{p} of the max supply issued', '{p} below the record'],
    'uk': ['Діапазон за рік', 'Мін.', 'Макс.', 'Випущено {p} від максимуму', 'До рекорду: {p}'],
    'ru': ['Диапазон за год', 'Мин.', 'Макс.', 'Выпущено {p} от максимума', 'До рекорда: {p}'],
    'es': ['Rango de 1 año', 'Mín.', 'Máx.', 'Emitido el {p} del suministro máximo', '{p} por debajo del récord'],
    'pt': ['Faixa de 1 ano', 'Mín.', 'Máx.', '{p} da oferta máxima emitida', '{p} abaixo do recorde'],
    'de': ['Spanne 1 Jahr', 'Tief', 'Hoch', '{p} des Maximalangebots ausgegeben', '{p} unter dem Rekord'],
    'fr': ['Fourchette sur 1 an', 'Bas', 'Haut', '{p} de l’offre maximale émise', '{p} sous le record'],
    'it': ['Intervallo 1 anno', 'Min', 'Max', 'Emesso il {p} dell’offerta massima', '{p} sotto il record'],
    'pl': ['Zakres z roku', 'Min.', 'Maks.', 'Wyemitowano {p} maksymalnej podaży', 'Do rekordu: {p}'],
    'tr': ['1 yıllık aralık', 'Düşük', 'Yüksek', 'Maksimum arzın {p} kadarı çıkarıldı', 'Rekorun {p} altında'],
    'nl': ['Bereik 1 jaar', 'Laag', 'Hoog', '{p} van het maximale aanbod uitgegeven', '{p} onder het record'],
    'id': ['Rentang 1 tahun', 'Terendah', 'Tertinggi', '{p} dari pasokan maksimum telah beredar', '{p} di bawah rekor'],
    'vi': ['Biên độ 1 năm', 'Thấp', 'Cao', 'Đã phát hành {p} nguồn cung tối đa', 'Thấp hơn kỷ lục {p}'],
    'th': ['ช่วงราคา 1 ปี', 'ต่ำสุด', 'สูงสุด', 'ออกแล้ว {p} ของอุปทานสูงสุด', 'ต่ำกว่าสถิติ {p}'],
    'hi': ['1 साल की रेंज', 'न्यूनतम', 'अधिकतम', 'अधिकतम सप्लाई का {p} जारी', 'रिकॉर्ड से {p} नीचे'],
    'ja': ['1年のレンジ', '安値', '高値', '最大供給量の{p}が発行済み', '最高値まで{p}'],
    'ko': ['1년 범위', '최저', '최고', '최대 공급량의 {p} 발행', '최고가 대비 {p}'],
    'zh': ['1 年区间', '最低', '最高', '已发行最大供应量的 {p}', '距历史最高 {p}'],
    'ar': ['نطاق سنة', 'الأدنى', 'الأعلى', 'صدر {p} من الحد الأقصى للمعروض', 'أدنى من القمة بنسبة {p}'],
    'fil': ['Saklaw sa 1 taon', 'Pinakamababa', 'Pinakamataas', '{p} ng max supply ang nailabas na', '{p} mas mababa sa record'],
}
SIDE = {lg: dict(zip(_K, v)) for lg, v in _T.items()}

# owner 2026-11-28: «how does the scale count?» — show the price now and say it is built from monthly closing prices
_N = {
    'en': ('Now', 'by monthly closing prices'), 'uk': ('Зараз', 'за цінами закриття місяців'), 'ru': ('Сейчас', 'по ценам закрытия месяцев'),
    'es': ('Ahora', 'según los cierres mensuales'), 'pt': ('Agora', 'pelos fechamentos mensais'), 'de': ('Jetzt', 'nach Monatsschlusskursen'),
    'fr': ('Maintenant', 'selon les clôtures mensuelles'), 'it': ('Ora', 'in base alle chiusure mensili'), 'pl': ('Teraz', 'wg cen zamknięcia miesięcy'),
    'tr': ('Şimdi', 'aylık kapanış fiyatlarına göre'), 'nl': ('Nu', 'op basis van maandslotkoersen'), 'id': ('Sekarang', 'berdasarkan harga penutupan bulanan'),
    'vi': ('Hiện tại', 'theo giá đóng cửa hằng tháng'), 'th': ('ตอนนี้', 'ตามราคาปิดรายเดือน'), 'hi': ('अभी', 'मासिक क्लोज़िंग कीमतों के आधार पर'),
    'ja': ('現在', '月末終値ベース'), 'ko': ('현재', '월말 종가 기준'), 'zh': ('现在', '按月收盘价'), 'ar': ('الآن', 'حسب أسعار الإغلاق الشهرية'),
    'fil': ('Ngayon', 'batay sa buwanang closing price'),
}
for _lg, (_a, _b) in _N.items():
    SIDE[_lg].update(now=_a, mnote=_b)

# /ath/ page for ALL assets (owner 2026-12-02): new H1 + lead ({n} = number of assets)
ATHX = {
    'en': ('How far is every asset from its record? Crypto, stocks, ETFs and gold', 'Bitcoin, Apple, gold and {n} other assets: how far each is below its all-time high, when the record was set and how much it must rise to get back. Search any coin or stock.'),
    'uk': ('Наскільки кожен актив нижчий за свій рекорд? Крипта, акції, ETF і золото', 'Біткоїн, Apple, золото і ще {n} активів: наскільки кожен нижчий за свій історичний максимум, коли було рекорд і скільки треба вирости, щоб повернутися. Знайдіть будь-яку монету чи акцію.'),
    'ru': ('Насколько каждый актив ниже своего рекорда? Крипта, акции, ETF и золото', 'Биткоин, Apple, золото и ещё {n} активов: насколько каждый ниже своего исторического максимума, когда был рекорд и сколько нужно вырасти, чтобы вернуться. Найдите любую монету или акцию.'),
    'es': ('¿Cuánto está cada activo por debajo de su récord? Cripto, acciones, ETF y oro', 'Bitcoin, Apple, oro y otros {n} activos: cuánto está cada uno por debajo de su máximo histórico, cuándo lo marcó y cuánto debe subir para volver. Busca cualquier moneda o acción.'),
    'pt': ('Quanto cada ativo está abaixo do recorde? Cripto, ações, ETFs e ouro', 'Bitcoin, Apple, ouro e outros {n} ativos: quanto cada um está abaixo da máxima histórica, quando ela foi marcada e quanto precisa subir para voltar. Busque qualquer moeda ou ação.'),
    'de': ('Wie weit liegt jeder Wert unter seinem Rekord? Krypto, Aktien, ETFs und Gold', 'Bitcoin, Apple, Gold und {n} weitere Werte: wie weit jeder unter seinem Allzeithoch liegt, wann der Rekord war und wie stark er steigen muss, um zurückzukommen. Suche jede Münze oder Aktie.'),
    'fr': ('À quelle distance de son record est chaque actif ? Crypto, actions, ETF et or', 'Bitcoin, Apple, l’or et {n} autres actifs : à quel point chacun est sous son plus haut historique, quand le record a été atteint et combien il doit monter pour y revenir. Cherchez n’importe quelle crypto ou action.'),
    'it': ('Quanto è lontano dal record ogni asset? Crypto, azioni, ETF e oro', 'Bitcoin, Apple, oro e altri {n} asset: quanto ognuno è sotto il massimo storico, quando è stato fissato il record e quanto deve salire per tornarci. Cerca qualsiasi moneta o azione.'),
    'pl': ('Jak daleko każde aktywo jest od rekordu? Krypto, akcje, ETF i złoto', 'Bitcoin, Apple, złoto i {n} innych aktywów: o ile każde jest poniżej historycznego szczytu, kiedy padł rekord i ile musi urosnąć, by wrócić. Znajdź dowolną monetę lub akcję.'),
    'tr': ('Her varlık rekorunun ne kadar altında? Kripto, hisseler, ETF ve altın', 'Bitcoin, Apple, altın ve {n} varlık daha: her biri tüm zamanların zirvesinin ne kadar altında, rekor ne zaman kırıldı ve geri dönmek için ne kadar yükselmeli. Herhangi bir coini veya hisseyi arayın.'),
    'nl': ('Hoe ver ligt elk bezit onder zijn record? Crypto, aandelen, ETF’s en goud', 'Bitcoin, Apple, goud en {n} andere beleggingen: hoe ver elk onder zijn all-time high ligt, wanneer het record was en hoeveel het moet stijgen om terug te komen. Zoek elke munt of elk aandeel.'),
    'id': ('Seberapa jauh setiap aset dari rekornya? Kripto, saham, ETF, dan emas', 'Bitcoin, Apple, emas, dan {n} aset lain: seberapa jauh masing-masing di bawah harga tertinggi sepanjang masa, kapan rekornya, dan berapa harus naik untuk kembali. Cari koin atau saham apa pun.'),
    'vi': ('Mỗi tài sản cách đỉnh kỷ lục bao xa? Crypto, cổ phiếu, ETF và vàng', 'Bitcoin, Apple, vàng và {n} tài sản khác: mỗi tài sản thấp hơn đỉnh mọi thời đại bao nhiêu, kỷ lục lập khi nào và cần tăng bao nhiêu để quay lại. Tìm bất kỳ đồng coin hay cổ phiếu nào.'),
    'th': ('แต่ละสินทรัพย์ต่ำกว่าสถิติสูงสุดแค่ไหน? คริปโต หุ้น ETF และทองคำ', 'บิตคอยน์ Apple ทองคำ และสินทรัพย์อีก {n} รายการ: แต่ละตัวต่ำกว่าจุดสูงสุดตลอดกาลเท่าไร ทำสถิติเมื่อไร และต้องขึ้นอีกเท่าไรจึงจะกลับไป ค้นหาเหรียญหรือหุ้นใดก็ได้'),
    'hi': ('हर एसेट अपने रिकॉर्ड से कितना नीचे है? क्रिप्टो, शेयर, ETF और सोना', 'बिटकॉइन, Apple, सोना और {n} दूसरे एसेट: हर एक अपने ऑल-टाइम हाई से कितना नीचे है, रिकॉर्ड कब बना और वापस पहुँचने के लिए कितना बढ़ना होगा। कोई भी कॉइन या शेयर खोजें।'),
    'ja': ('各資産は最高値からどれだけ下にある？暗号資産・株・ETF・金', 'ビットコイン、Apple、金など{n}以上の資産：それぞれ最高値からどれだけ下にあるか、最高値はいつか、戻るにはどれだけ上がる必要があるか。どの銘柄でも検索できます。'),
    'ko': ('각 자산은 최고가에서 얼마나 떨어져 있을까? 크립토·주식·ETF·금', '비트코인, Apple, 금 등 {n}개 이상의 자산: 각각 역대 최고가보다 얼마나 낮은지, 최고가는 언제였는지, 회복하려면 얼마나 올라야 하는지. 어떤 코인이나 주식이든 검색하세요.'),
    'zh': ('每种资产距离历史最高价还有多远？加密货币、股票、ETF 和黄金', '比特币、苹果、黄金以及其他 {n} 种资产：各自比历史最高价低多少、最高价出现在何时、需要上涨多少才能回到高点。可搜索任意币种或股票。'),
    'ar': ('كم يبعد كل أصل عن قمته القياسية؟ الكريبتو والأسهم وصناديق ETF والذهب', 'بيتكوين وApple والذهب و{n} أصلًا آخر: كم ينخفض كل منها عن أعلى مستوى تاريخي، ومتى سُجّلت القمة، وكم يجب أن يرتفع ليعود إليها. ابحث عن أي عملة أو سهم.'),
    'fil': ('Gaano kalayo ang bawat asset sa record nito? Crypto, stocks, ETF at ginto', 'Bitcoin, Apple, ginto at {n} pang asset: gaano kababa ang bawat isa sa all-time high nito, kailan naitala ang record at gaano kalaki dapat ang itaas para makabalik. Hanapin ang anumang coin o stock.'),
}

# /ath/ bottom (owner 2026-12-02): «at or near the record now» instead of the bitcoin-crashes table — (heading, note)
ATHN = {
 'en': ('Near the record right now', 'Assets trading within 3% of their all-time high (stocks: highest daily price, splits included), biggest first.'),
 'uk': ('Зараз біля рекорду', 'Активи, які торгуються не далі ніж за 3% від історичного максимуму (акції — найвища денна ціна з урахуванням поділу акцій), найбільші першими.'),
 'ru': ('Сейчас у рекорда', 'Активы, которые торгуются не дальше 3% от исторического максимума (акции — самая высокая дневная цена с учётом сплитов), крупнейшие первыми.'),
 'es': ('Cerca del récord ahora', 'Activos a menos de un 3% de su máximo histórico (acciones: precio diario más alto, con splits), los más grandes primero.'),
 'pt': ('Perto do recorde agora', 'Ativos a menos de 3% da máxima histórica (ações: maior preço diário, com desdobramentos), os maiores primeiro.'),
 'de': ('Gerade nahe am Rekord', 'Werte, die weniger als 3 % unter ihrem Allzeithoch notieren (Aktien: höchster Tageskurs, Splits berücksichtigt), die größten zuerst.'),
 'fr': ('Près du record en ce moment', 'Actifs à moins de 3 % de leur plus haut historique (actions : plus haut journalier, divisions comprises), les plus gros d\'abord.'),
 'it': ('Vicino al record ora', 'Asset entro il 3% dal massimo storico (azioni: prezzo giornaliero più alto, frazionamenti inclusi), prima i più grandi.'),
 'pl': ('Teraz blisko rekordu', 'Aktywa notowane nie dalej niż 3% od rekordu (akcje: najwyższa cena dzienna z uwzględnieniem splitów), od największych.'),
 'tr': ('Şu an rekora yakın', 'Tüm zamanların zirvesine %3\'ten yakın işlem gören varlıklar (hisseler: bölünmeler dahil en yüksek günlük fiyat), en büyükler önce.'),
 'nl': ('Nu dicht bij het record', 'Assets binnen 3% van hun all-time high (aandelen: hoogste dagkoers, splitsingen meegerekend), grootste eerst.'),
 'id': ('Dekat rekor saat ini', 'Aset yang diperdagangkan dalam 3% dari harga tertinggi sepanjang masa (saham: harga harian tertinggi, termasuk stock split), terbesar dulu.'),
 'vi': ('Đang sát kỷ lục', 'Tài sản cách đỉnh mọi thời đại dưới 3% (cổ phiếu: giá cao nhất trong ngày, đã tính chia tách), lớn nhất trước.'),
 'th': ('ใกล้สถิติสูงสุดตอนนี้', 'สินทรัพย์ที่ห่างจากจุดสูงสุดตลอดกาลไม่เกิน 3% (หุ้น: ราคาสูงสุดรายวัน รวมการแตกหุ้น) เรียงจากใหญ่สุด'),
 'hi': ('अभी रिकॉर्ड के पास', 'जो एसेट अपने ऑल-टाइम हाई से 3% के भीतर हैं (शेयर: स्प्लिट सहित सबसे ऊँची दैनिक कीमत), सबसे बड़े पहले।'),
 'ja': ('いま最高値に近い銘柄', '過去最高値から3%以内で取引されている銘柄（株式は分割を考慮した日中最高値）、規模の大きい順。'),
 'ko': ('지금 최고가 근처', '역대 최고가에서 3% 이내에 거래되는 자산(주식: 액면분할 반영 일중 최고가), 큰 순서.'),
 'zh': ('目前接近历史新高', '距历史最高价不到 3% 的资产（股票按拆股调整后的日内最高价），按规模排序。'),
 'ar': ('قريبة من القمة الآن', 'أصول تتداول على بعد أقل من 3% من أعلى مستوى تاريخي (الأسهم: أعلى سعر يومي مع احتساب التجزئة)، الأكبر أولًا.'),
 'fil': ('Malapit sa record ngayon', 'Mga asset na nasa loob ng 3% ng all-time high (stocks: pinakamataas na presyo sa isang araw, kasama ang split), pinakamalaki muna.'),
}

# Asset tables (owner 2026-12-03): «To the record» column = how much the price must rise to reach its all-time high (replaces «DCA 1 year»)
ATHC = {
    'en': ('To record', 'How much the price must rise to reach its all-time high'),
    'uk': ('До рекорду', 'На скільки має вирости ціна, щоб повернутися до історичного максимуму'),
    'ru': ('До рекорда', 'На сколько должна вырасти цена, чтобы вернуться к историческому максимуму'),
    'es': ('Al récord', 'Cuánto debe subir el precio para volver a su máximo histórico'),
    'pt': ('Até o recorde', 'Quanto o preço precisa subir para voltar à máxima histórica'),
    'de': ('Bis Rekord', 'Wie stark der Kurs steigen muss, um sein Allzeithoch zu erreichen'),
    'fr': ('Au record', 'De combien le prix doit monter pour retrouver son plus haut historique'),
    'it': ('Al record', 'Quanto deve salire il prezzo per tornare al massimo storico'),
    'pl': ('Do rekordu', 'O ile musi wzrosnąć cena, by wrócić do rekordu wszech czasów'),
    'tr': ('Rekora', 'Fiyatın tüm zamanların zirvesine dönmesi için ne kadar yükselmesi gerektiği'),
    'nl': ('Tot record', 'Hoeveel de prijs moet stijgen om de all-time high te halen'),
    'id': ('Ke rekor', 'Berapa harga harus naik untuk kembali ke rekor tertinggi'),
    'vi': ('Đến kỷ lục', 'Giá cần tăng bao nhiêu để quay lại đỉnh mọi thời đại'),
    'th': ('ถึงสถิติ', 'ราคาต้องขึ้นอีกเท่าไรจึงจะกลับไปที่จุดสูงสุดตลอดกาล'),
    'hi': ('रिकॉर्ड तक', 'ऑल-टाइम हाई तक लौटने के लिए कीमत को कितना बढ़ना होगा'),
    'ja': ('最高値まで', '過去最高値に戻るには価格があと何%上がる必要があるか'),
    'ko': ('최고가까지', '역대 최고가로 돌아가려면 가격이 얼마나 올라야 하는지'),
    'zh': ('距新高', '价格需上涨多少才能回到历史最高价'),
    'ar': ('حتى القمة', 'كم يجب أن يرتفع السعر ليعود إلى أعلى مستوى تاريخي'),
    'fil': ('Hanggang record', 'Gaano kailangang tumaas ang presyo para bumalik sa all-time high'),
}
