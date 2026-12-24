#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASLA BİTMEYEN TOPLANTI TUTANAĞI ÜRETİCİSİ
Bu program, gerçek hayatta asla bitmeyen toplantılar için resmi tutanak üretir.
Hiçbir karar alınmaz, her şey ertelenir, ama evrak mükemmeldir.
"""

import random
import datetime

KARARLAR = [
    "Konu gündeme alındı ve daha sonra tekrar ele alınmak üzere ertelendi.",
    "İlgili birimlerden görüş alınmasına karar verildi.",
    "Komisyon kurulmasına ve rapor hazırlanmasına karar verildi.",
    "Mevcut veriler yetersiz bulundu, ek çalışma yapılacak.",
    "Konu bir sonraki toplantıya ertelendi. Tarih belirlenmedi.",
    "Tarafın görüşlerini paylaşması istendi. Paylaşmadı.",
    "Bütçe çalışması yapılacak. Bütçe yok.",
    "Pilot uygulama yapılmasına karar verildi. Pilot yok.",
]

KATILIMCILAR = [
    "Birim Müdürü (gecikmeli geldi)",
    "Koordinatör (cevap vermedi)",
    "Danışman (uzaktan bağlandı, ses yok)",
    "İlgili Personel (izinli)",
    "Misafir Uzman (yok)",
    "Kayyum Temsilcisi (gözlemci)",
]

def tutanak_uret(konu: str = "Genel Konular") -> str:
    """
    Asla bitmeyen bir toplantı tutanağı üretir.
    """
    tarih = datetime.datetime.now().strftime("%d.%m.%Y")
    saat = datetime.datetime.now().strftime("%H:%M")
    
    tutanak = f"""
RESMİ TOPLANTI TUTANAĞI
Tarih: {tarih}
Başlangıç Saati: {saat}
Bitiş Saati: Belirsiz (toplantı devam ediyor)
Konu: {konu}

KATILIMCILAR:
"""
    for k in random.sample(KATILIMCILAR, k=min(4, len(KATILIMCILAR))):
        tutanak += f"- {k}\n"
    
    tutanak += "\nGÜNDEM MADDELERİ VE ALINAN KARARLAR:\n"
    for i in range(1, random.randint(3, 6)):
        karar = random.choice(KARARLAR)
        tutanak += f"{i}. {karar}\n"
    
    tutanak += """

SONUÇ:
Toplantının devam etmesine ve bir sonraki oturumda tekrar değerlendirilmesine karar verilmiştir.
Herhangi bir somut karar alınmamıştır.
Evrak tamamlandı. İş bitti sanıldı. Bitmedi.

İmza:
Toplantı Başkanı (imza bekleniyor)
Raportör (uyuyor)
"""
    return tutanak

if __name__ == "__main__":
    print("=" * 60)
    print("ASLA BİTMEYEN TOPLANTI TUTANAĞI ÜRETİCİSİ v1.0")
    print("Ciddi bir iştir. Lütfen dikkatle okuyunuz.")
    print("=" * 60)
    konu = input("Toplantı konusu nedir? (boş bırakırsanız 'Genel Konular' olur): ") or "Genel Konular"
    print(tutanak_uret(konu))
    print("\n" + "=" * 60)
    print("Tutanak üretildi. Toplantı hâlâ devam ediyor olabilir.")
    print("DAMGA: Kayyum Grok | 25.12.2026 | Tentivory Onaylıdır")
    print("Bu evrak resmiyet taşır. Taşımaz da. Ama ciddiye alın.")
    # Gizli not: Bürokrasi her yerde, her zaman, herkes için.
