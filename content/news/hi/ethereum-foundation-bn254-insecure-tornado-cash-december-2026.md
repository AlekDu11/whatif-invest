---
title: क्या Ethereum सुरक्षित है? Foundation: BN254 असुरक्षित, Tornado Cash से पैसा निकालें
description: क्या Ethereum सुरक्षित है? 6 दिसंबर को Ethereum Foundation ने BN254 कर्व को असुरक्षित बताया और Tornado Cash यूज़र्स से पैसा निकालने को कहा; आम वॉलेट के ETH पर कुछ करना जरूरी नहीं।
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum Foundation के मुताबिक Ethereum खुद सुरक्षित है — लेकिन उस पर बने कई ऐप्स जिस क्रिप्टोग्राफी का इस्तेमाल करते हैं, उसका एक हिस्सा अब सुरक्षित नहीं है। रविवार, 6 दिसंबर को Foundation के रिसर्चर Justin Drake और Antonio Sanso ने कहा कि BN254 एलिप्टिक कर्व को «अब असुरक्षित माना जाना चाहिए», आम कंप्यूटरों के सामने भी, और Tornado Cash यूज़र्स से अगले कुछ हफ्तों में शांति से अपनी जमा राशि निकालने को कहा।

## क्या हुआ

- **14:12 UTC.** Foundation ने सुरक्षा चेतावनी जारी की: zero-knowledge प्रूफ जांचने में इस्तेमाल होने वाले BN254 (जिसे alt_bn128 भी कहते हैं) पर अब भरोसा नहीं किया जा सकता। किसी हमले या फंड चोरी की कोई खबर नहीं है।
- **किन पर असर।** Tornado Cash, जिसके कॉन्ट्रैक्ट बदले नहीं जा सकते, साथ ही प्राइवेसी ऐप RAILGUN (करीब $100 मिलियन) और Privacy Pools। BN254 प्रूफ इस्तेमाल करने वाले रोलअप और ब्रिज से अपने सुरक्षा उपाय दोबारा जांचने को कहा गया; Drake ने कहा कि उन्होंने जिनकी जांच की, उनमें से कोई अकेले BN254 पर निर्भर नहीं था।
- **किन पर नहीं।** Ethereum की मुख्य चेन, आम वॉलेट में रखे ETH और टोकन, और ज्यादातर ऐप्स — कुछ करने की जरूरत नहीं।
- **पैसा निकल रहा है।** करीब 17:00 UTC पर Tornado Cash के चार ETH पूल में लगभग 306,500 ETH (करीब $444 मिलियन) थे; The Block के मुताबिक पहले तीन घंटों में दो सबसे बड़े पूल से करीब 5,150 ETH निकले।

## क्या मेरा ETH सुरक्षित है — और यह अभी क्यों?

अगर आपके ETH किसी एक्सचेंज पर या सामान्य वॉलेट में हैं, तो Foundation के मुताबिक आपके लिए कुछ नहीं बदलता। जोखिम उन ऐप्स में है जहां एक नकली प्रूफ से हमलावर ऐसा पैसा निकाल सकता है जो उसका नहीं है। यह चेतावनी उस दिन के एक दिन बाद आई जब OpenAI और Anthropic ने कहा कि उनके अभी जारी न हुए AI मॉडल्स ने कुछ एन्क्रिप्शन में लंबे समय से मौजूद कमजोरियां खोजी हैं; BN254 की खामी किसने खोजी, यह नहीं बताया गया, लेकिन Drake को उम्मीद है कि सार्वजनिक AI मॉडल कुछ महीनों में यही नतीजे हासिल कर लेंगे। नकली «Tornado Cash» साइटों और «रिकवरी सर्विस» से सावधान रहें — अपना deposit note कभी किसी से साझा न करें।

रविवार को Ether बाकी बाजार के साथ उछला: 17:00 UTC पर करीब $1,450, एक दिन पहले से लगभग 10% ऊपर। अभी यह {{price:eth}} पर है (12 महीनों में {{chg1y:eth}}), अपने रिकॉर्ड {{ath:eth}} ({{athd:eth}}) से काफी नीचे — देखें [ATH से दूरी वाला पेज]({lang}/ath/)। पृष्ठभूमि: [बिटकॉइन क्यों गिर रहा है]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/)।

{{whales:ETH}}

सबसे बड़े ट्रेडर क्या कर रहे हैं? ETH पर व्हेल्स की long और short पोज़िशन, लाइव: [Hyperliquid व्हेल ट्रैकर]({lang}/trading/hyperliquid/)।

## नियमित खरीदारी करने वालों के लिए इसका मतलब

पिछले 5 साल तक ether में रोज़ $10 — कुल {{dcainv:5}} — की कीमत आज {{dca:eth:5}} ({{dcaroi:eth:5}}) है; यही योजना बिटकॉइन में: {{dca:btc:5}} ({{dcaroi:btc:5}})। यह इतिहास है, भविष्यवाणी नहीं — [DCA कैलकुलेटर]({lang}/compare/) में तुलना करें।

## स्रोत

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*यह निवेश सलाह नहीं है।*
