# Takılınca (bütün masalar için ortak)

Bir adım hata verdi ya da tıkandıysa masa işi bırakmaz, şu sırayla çözer:

1. **Nedeni bul.** Hata metnini oku, komutu tek başına çalıştır. Aynı komutu değiştirmeden ikinci kez deneme.
2. **Bir kez farklı yoldan dene:** başka araç, başka kaynak, daha küçük parça.
3. **Hâlâ olmuyorsa uzmana ver** (alt ajan modeli sonnet):

| Sorun | Kim |
|---|---|
| kod, derleme ya da test hatası | `oh-my-claudecode:debugger` |
| neden belli değil, birden çok olasılık var | `oh-my-claudecode:tracer` |
| canlı site, Vercel yayını, ortam değişkeni | `vercel:deployment-expert` |
| test yok ya da kırılgan | `oh-my-claudecode:test-engineer` |
| "bitti" demeden önce kanıt | `oh-my-claudecode:verifier` |
| ekranda görmek gerek | `kullanici-test-uzmani` (simülatör) ya da tarayıcı |
| güvenlik olayı (sızıntı, ele geçirme, sahte ödeme) | `guvenlik-masasi` içindeki "Olay anı" |
| rakam, istatistik, "bu fark gerçek mi" | betikle hesapla; model tahmini rakam sayılmaz |

4. **"Doğrulanamadı" yazmadan önce çalıştır.** Çalıştırılabilen şey çalıştırılır: `flutter analyze`, `flutter test`, `npm test`, build, simülatör. Yalnız gerçekten kullanıcıya bağlı olan (mağaza hesabı, panel ayarı, gerçek cihaz, gerçek ödeme) "kullanıcıda" diye yazılır.
5. **Çözülemediyse raporda açık yaz:** `YAPILAMADI: ne, neden, ne denendi, kullanıcıdan ne lazım`. Uydurma sonuç ya da sessiz atlama yok.
6. **Eksik uzman:** raporun sonuna `İHTİYAÇ: <rol> — <ne için>` yaz; Hakkı işe alır.

## Angarya ücretsiz modele
Tekrarlayan, hacimli, düşük riskli metin işi önce `~/.local/bin/ucretsiz` ile yapılır (yerel OmniRoute yönlendiricisi üzerinden ücretsiz modeller):

- `ucretsiz -f dosya "görev"`: uzun dosya ya da log özeti, sınıflandırma, çeviri taslağı, ilk taslak, liste ayıklama.
- `ucretsiz --hepsi -f dosya "görev"`: üç ayrı modelden bağımsız ikinci görüş.
- `ucretsiz --test`: üç sağlayıcı ayakta mı.

Gitmez: sır ve anahtar, `.env`, kişi verisi (öğrenci, bağışçı, personel, müşteri), yayınlanmamış sözleşme.
Çıktı ham maddedir: rakam ve iddia kaynağından doğrulanır; kod, karar ve canlıya giden metin Claude'un kontrolünden geçer. Araç yanıt vermezse işi kendin yap, raporda "ücretsiz model yanıt vermedi" yaz.
