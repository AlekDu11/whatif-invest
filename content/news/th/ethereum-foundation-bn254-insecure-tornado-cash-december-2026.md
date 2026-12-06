---
title: Ethereum ปลอดภัยไหม? Foundation ชี้ BN254 ไม่ปลอดภัย แนะผู้ใช้ Tornado Cash ถอนเงิน
description: Ethereum ปลอดภัยไหม? 6 ธ.ค. Ethereum Foundation ระบุว่าเคิร์ฟ BN254 ไม่ปลอดภัยและขอให้ผู้ใช้ Tornado Cash ถอนเงิน ส่วน ETH ในวอลเล็ตทั่วไปไม่ต้องทำอะไร
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
ตัว Ethereum เองยังปลอดภัย ตามที่ Ethereum Foundation ระบุ — แต่วิทยาการเข้ารหัสส่วนหนึ่งที่แอปจำนวนมากบนเครือข่ายใช้อยู่นั้นไม่ปลอดภัยแล้ว เมื่อวันอาทิตย์ที่ 6 ธันวาคม นักวิจัยของ Foundation อย่าง Justin Drake และ Antonio Sanso กล่าวว่าเคิร์ฟวงรี BN254 «ควรถือว่าไม่ปลอดภัยแล้ว» แม้กับคอมพิวเตอร์ทั่วไป และขอให้ผู้ใช้ Tornado Cash ค่อย ๆ ถอนเงินฝากออกอย่างใจเย็นภายในไม่กี่สัปดาห์ข้างหน้า

## เกิดอะไรขึ้น

- **14:12 UTC** Foundation เผยแพร่คำเตือนด้านความปลอดภัย: BN254 (หรือ alt_bn128) ที่ใช้ตรวจสอบหลักฐานแบบ zero-knowledge ไม่สามารถไว้วางใจได้อีกต่อไป ยังไม่มีรายงานการโจมตีหรือเงินถูกขโมย
- **ใครได้รับผลกระทบ** Tornado Cash ซึ่งสัญญาอัจฉริยะแก้ไขไม่ได้ รวมถึงแอปด้านความเป็นส่วนตัว RAILGUN (ราว 100 ล้านดอลลาร์) และ Privacy Pools ส่วน rollup และบริดจ์ที่ใช้หลักฐาน BN254 ถูกขอให้ตรวจสอบระบบป้องกันอีกครั้ง Drake กล่าวว่าไม่มีระบบใดที่เขาตรวจสอบพึ่งพา BN254 เพียงอย่างเดียว
- **ใครไม่ได้รับผลกระทบ** เชนหลักของ Ethereum, ETH และโทเคนในวอลเล็ตทั่วไป รวมถึงแอปส่วนใหญ่ — ไม่ต้องทำอะไร
- **เงินเริ่มเคลื่อน** พูล ETH ทั้งสี่ของ Tornado Cash มีราว 306,500 ETH (ประมาณ 444 ล้านดอลลาร์) เมื่อราว 17:00 UTC และมีราว 5,150 ETH ไหลออกจากสองพูลใหญ่ที่สุดในสามชั่วโมงแรก ตามข้อมูลของ The Block

## ETH ของฉันปลอดภัยไหม — และทำไมถึงเป็นตอนนี้?

หากคุณถือ ETH บนกระดานเทรดหรือในวอลเล็ตทั่วไป Foundation บอกว่าไม่มีอะไรเปลี่ยนสำหรับคุณ ความเสี่ยงอยู่ที่แอปซึ่งหลักฐานปลอมเพียงชิ้นเดียวอาจทำให้ผู้โจมตีถอนเงินที่ไม่ใช่ของตัวเองได้ คำเตือนนี้มาหนึ่งวันหลังจาก OpenAI และ Anthropic ระบุว่าโมเดล AI ที่ยังไม่เปิดตัวพบจุดอ่อนที่มีมานานในการเข้ารหัสบางประเภท ยังไม่มีการเปิดเผยว่าใครพบช่องโหว่ของ BN254 แต่ Drake คาดว่าโมเดล AI สาธารณะจะได้ผลลัพธ์เดียวกันภายในไม่กี่เดือน ระวังเว็บไซต์ «Tornado Cash» ปลอมและ «บริการกู้คืนเงิน» — อย่าแชร์ deposit note ของคุณเด็ดขาด

Ether ดีดตัวขึ้นพร้อมตลาดในวันอาทิตย์: ราว 1,450 ดอลลาร์เมื่อ 17:00 UTC สูงกว่าวันก่อนหน้าประมาณ 10% ตอนนี้ซื้อขายที่ {{price:eth}} ({{chg1y:eth}} ในรอบ 12 เดือน) ยังห่างจากสถิติสูงสุด {{ath:eth}} ({{athd:eth}}) อยู่มาก — ดู[หน้าระยะห่างจาก ATH]({lang}/ath/) เบื้องหลัง: [ทำไมบิทคอยน์ร่วง]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/)

{{whales:ETH}}

เทรดเดอร์รายใหญ่ที่สุดกำลังทำอะไร? สถานะ long และ short ของวาฬใน ETH แบบเรียลไทม์: [ตัวติดตามวาฬ Hyperliquid]({lang}/trading/hyperliquid/)

## ความหมายสำหรับคนที่ซื้อสม่ำเสมอ

ลงทุน 10 ดอลลาร์ต่อวันใน ether ตลอด 5 ปีที่ผ่านมา — รวม {{dcainv:5}} — วันนี้มีมูลค่า {{dca:eth:5}} ({{dcaroi:eth:5}}) แผนเดียวกันในบิทคอยน์: {{dca:btc:5}} ({{dcaroi:btc:5}}) นี่คือข้อมูลในอดีต ไม่ใช่การคาดการณ์ — เปรียบเทียบได้ใน[เครื่องคำนวณ DCA]({lang}/compare/)

## แหล่งที่มา

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*ไม่ใช่คำแนะนำการลงทุน*
