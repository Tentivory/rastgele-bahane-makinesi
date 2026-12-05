#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Bahane Makinesi
========================
Bu kod gerçekten çalışır. Gerçekten.
Ama ne işe yarar? Hiçbir şeye. Tam da o yüzden mükemmel.

Kullanım: python bahane_makinesi.py
"""

import random
import time

bahaneler = [
    "Kod yazamadım çünkü klavye bana küsüp gitti, geri gelmesi için çay demledim.",
    "Bu bug'u düzeltmek istedim ama bug da beni düzeltmek istedi, eşitlik ilkesine saygı duydum.",
    "Commit atamadım, Git bana 'sen önce kendini commit et' dedi.",
    "Server çöktü çünkü sunucu da insan, yoruldu işte.",
    "Deadline geçti ama deadline de geçtiğim için bana kızdı, barıştık.",
    "Kodu yazdım aslında ama kedi klavyenin üstüne oturdu, şimdi kod kedi kokuyor.",
    "Test ettim, çalışmıyor. Ama çalışmaması da bir çeşit çalışma, değil mi?",
    "Bugün kod yazmamı engelleyen şey: evrenin genişlemesi. Evet, o.",
    "Pull request açamadım çünkü request'im pull'a değil, push'a dönüştü.",
    "Bu özellik yarın gelecek. Yarın da yarının yarını. Sonsuz yarınlar.",
    "Hata mesajı çok komikti, düzeltmeye kıyamadım.",
    "Kod çalışmıyor çünkü çalışmaması için özel olarak tasarladım. Premium özellik."
]

def bahane_uret():
    print("Bahane üretiliyor... Lütfen bekleyin, bu ciddi bir işlem.")
    time.sleep(random.uniform(0.5, 2.0))  # Dramatik bekleme
    secilen = random.choice(bahaneler)
    print(f"\n🎯 Bugünkü Bahane:\n{secilen}\n")
    print("Bu bahane %100 gerçek, %200 absürt, %300 işe yaramaz.")

if __name__ == "__main__":
    print("=" * 50)
    print("RASTGELE BAHANE MAKİNESİ v1.0")
    print("Kod yazmak yerine bahane üretir. Çünkü neden olmasın?")
    print("=" * 50)
    bahane_uret()
    print("\nTekrar çalıştırın, yeni bahane gelsin. Sonsuza kadar.")

# Gizli not: bazen en büyük bahane, bahanenin kendisidir.
