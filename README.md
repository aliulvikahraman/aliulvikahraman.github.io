# AUK Eğitim Portalı — Arapça Harf Yazım Stüdyosu

Bu paket, **AUK Eğitim Portalı** için sıfırdan yeniden kodlanmış, çevrimdışı (USB / Pardus akıllı tahta) ortamda harici bağlantıya ihtiyaç duymadan çalışan **tek-kaynak SVG** Arapça Harf Yazım Stüdyosu modülünü içerir.

## Paket İçeriği
- `index.html` — Tüm 28 harfin tek-kaynak SVG (`viewBox="0 0 240 240"`) rehber ve animasyon yollarını, kalem ucu göstergesini, adım adım ilerleme modunu ve dokunmatik/kalem destekli serbest çizim (Canvas) katmanını tek dosyada barındırır.
- `README.md` — Kurulum ve kullanım notları.

## Öne Çıkan Düzeltmeler
- Arka plandaki soluk rehber çizgi ile mavi animasyon yolu **birebir aynı `d` koordinatlarını** kullanır; kayma, aynalanma veya font uyuşmazlığı oluşmaz.
- **ج ح خ ص ض ط ظ** başta olmak üzere 28 harfin tamamı gövde → dikey çizgi → nokta (nuqta) sırasıyla çizilir.
- Harici CDN veya internet bağlantısı gerektirmez; GitHub Pages'e yüklenebilir veya USB bellekten doğrudan tarayıcıda açılabilir.

## Klavye Kısayolları
- **Space**: Oynat / Tekrarla
- **← / →**: Önceki / Sonraki harf
- **S**: Adım adım ilerle
- **C**: Serbest çizimi temizle
