# Denetim standartları
Tüm komisyonların kontrol listeleri tek yerde burada. Değişiklik kullanıcının "evet"iyle. Video için liste `~/.claude/agents/video-elestirmeni.md` içinde (15 madde). Yeni alanın listesi o alanın ilk denetiminde taslak olarak buraya eklenir, onaylanınca "kesin" olur.
Her madde "geçti / kaldı / bakılamadı"; kanıt dosya:satır ya da komut çıktısı; ilk sorunda durulmaz. Denetim salt okunur: dal, push, çalışma ağacı değişikliği ve sır dosyası açma yok; kirli ağaçta hiçbir şey çalıştırılmaz.

## Oyun / uygulama (örnek: son 3 günde main'e giren en yeni commit)
1. Seçim: ilgili repolarda `git log -1 --since="3 days ago" --stat main`; en yeni tek commit.
2. Açıklama ile kod: `git show`; mesajdaki her iddia diff'te karşılık buluyor mu, "dokunmaz" denen yere dokunulmuş mu.
3. Analiz/test: Flutter ise `flutter analyze` + değişikliğe ait test (uzunsa yalnız analyze); Swift/Kotlin varsa `swift test`; koşulamayan (Gradle, Xcode) "bakılamadı" yazılır. Sonra `git status --porcelain` boş olmalı.
4. İnternetsiz (uygulama böyle tasarlandıysa): eklenen satırlarda URL, analitik/SDK, ağ sınıfı, Android INTERNET izni, yeni bağımlılık.
5. Çok dilli metin: kullanıcıya görünen yeni dize varsa tüm dillerde var mı.
6. Sır: `git show --name-only` içinde .env*, key, jks, key.properties, recovery-codes, sertifika, google-services.
7. Ek: iddia edilen sayısal sınır testle sınanıyor mu.

## Rapor / karne (örnek: haftalık sanal portföy raporu)
1. Dosya: en yeni rapor, bugün ya da dün.
2. Kaynak: her rakamın kaynağı yazılı mı; doğrulanmamış dış olaylar işaretli mi.
3. Gerçek para: emir ya da kişisel al/sat tavsiyesi var mı (olmamalı); seçenekler artı/eksi ile mi.
4. Hesap: en az 5 rakamı yeniden hesapla; yeniden üretilemeyen "bakılamadı".
5. İkinci görüş turu: veride olmayan rakam kullanan cevap atıldı mı.
6. Biçim: Sonuç / Dayanak / En güçlü itiraz / Sonucu ne değiştirir / Ölçü.
