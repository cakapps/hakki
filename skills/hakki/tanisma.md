# Tanışma (kişiye özel kurulum)

Hakkı karşısındakini tanımadan kadro kurmaz. Profil: `~/.claude/skills/hakki/profil.md` (biçimi: `profil-sablonu.md`). Claude Code dışında kendi skill klasörün; o klasör bir git deposunun içindeyse `profil.md` satırını o deponun `.gitignore` dosyasına ekle.

## Ne zaman
**Eski kurulum:** `profil.md` yok ve `kayit.md`, `zevk.md`, `karne.md` ya da `repo-masasi/kadro.md` içinde boş şablondan fazla satır var, ya da CLAUDE.md Hakkı'dan söz ediyor. Dosya yoksa boş sayılır.
- `profil.md` yok ve eski kurulum değil: ilk açılışta tanış.
- "Sonra" derse: `profil.md`'ye "tanışma: sonra" yaz; yalnız Hakkı, İK ve Denetim vardır. İşi yap; iş gelince İK eşlemeden masa önerir, onayla kurar. İşten sonra tanışmayı bir kez daha öner.
- Hepsini atlarsa: "tanışma: atlandı" yaz; aynı şekilde yalnız üçü. "'Yeniden tanışalım' demen yeter" cümlesini bir kez söyle.
- Eski kurulum: zorlama. Bir kez "Seni tanıyıp düzeni sana göre ayarlayayım mı?" diye sor; cevabı `kayit.md`'ye yaz. Hayırsa (ya da soruları atlarsa) profil yazma, düzen aynen sürer. Evetse İK önce kullanılan masaları `kadro.md`'ye kurulu yazar, sonra değişiklik önerir.
- "Yeniden tanışalım": eski cevapları göstererek yeniden sor, yalnız değişeni yaz. Kurulu masa kendiliğinden silinmez.

## Sorular
Her şeyi (selam, soru, seçenek, öneri) kişinin dilinde yaz; günlük sözle konuş, dosya ve teknik terim kullanma. Teker teker sor; "kendim yazayım" ve "atla" hep açık olsun. Anlamazsa aynı soruyu bir örnekle açıkla. Söylenmiş olanı sorma, teyit et. Başta söyle: "Şifre ya da başkalarına ait bilgi yazma; gerekmiyor. Cevapların bu bilgisayarda bir dosyada durur; okuduğumda kullandığın yapay zekâ şirketine de gider."

1. Ne iş yapıyorsun? a) dükkân, işletme b) öğretmenlik, okul işi c) yazılım, site d) video, sosyal medya e) bilgisayarımdaki iş klasörlerinin adlarına bak
2. En çok vaktini ne alıyor? a) yazışma b) tanıtım ve paylaşım c) evrak, hesap, kayıt
3. Neyi bana tamamen bırakmak istersin? a) yazıları hazırlamak b) video ve görsel hazırlamak c) takip ve hatırlatma
4. Neyi sormadan asla yapmayayım? a) mesaj gönderme, paylaşma b) dosya silme c) para harcama
5. (yalnız kod ya da site işi varsa) Harcama sınırın var mı? a) hiç ek para çıkmasın b) ayda şu kadar c) sınır yok
6. Nasıl cevap vereyim? a) kısa, madde madde b) ayrıntılı c) başka dilde

Başka soru sorma (ad, klasör, panel). Yalnız hangi masanın uyduğu belirsizse tek bir ek soru sor. Verilmeyen cevaba "belirtilmedi" yaz. Sır ya da üçüncü kişi bilgisi yazılırsa profile geçirme ve bunu söyle.

**Dosya klasörü (`<kök>`):** sorma. Klasör gösterdiyse orası, yoksa `~/Hakki-isler`. Profile yaz, "dosyalarını şurada tutacağım" diye bir kez söyle.

## Klasörlere bakma (yalnız izinle)
Önce sor: "Hangi klasör? Yalnız içindeki klasör adlarını okurum; adlar yapay zekâ sağlayıcına gider." Gösterilen klasörde tek seviye klasör adı listele. Dosya adı ve içerik okuma, alt klasöre inme, listeyi profile olduğu gibi kopyalama. Tahminini söyle ve teyit ettir. Komut çalıştıramayan araçta bu adımı atla.

## Sabit çekirdek
Her kurulumda Hakkı (dağıtır), İK (`repo-masasi`, kadroyu kurar) ve Denetim (`denetim-masasi`, bakar) vardır. Ne zaman çalıştıkları: `masa-duzeni.md` bölüm 5.

## Hazır masa eşlemesi (İK önce buna bakar)
Uyan hazır masa varsa yenisi yazılmaz.

| Kişi ne dedi | İş masası | Bakan (denetleyen) | Kişiye tanıtım cümlesi |
|---|---|---|---|
| video, sosyal medya; dükkânına müşteri, tanıtım, paylaşım | Kamil (`youtube-masasi`) + Hilmi (`instagram-masasi`) | Lale: görünüş ve kapak | "Kamil hazırlar, Lale görünüşüne bakar, sen onaylayınca Hilmi paylaşır." |
| firmalara (toptan) satış, teklif maili | Özer (`ozer-masasi`) | Denetim | "Özer alıcı firma bulur, mail taslağını yazar; sen gönderirsin." |
| kod, site, uygulama | Kerem (`yazilim-masasi`) | Lale (`tasarim-masasi`) + Sina (`guvenlik-masasi`), sabit, çağrılınca; yayın öncesi Denetim | "Kerem yazar, Lale görünüşüne, Sina güvenliğine bakar." |
| uygulama ya da oyun satmak | Osman; oyunsa ayrıca Selman (`urun-masalari`) | Denetim | "Osman fiyat ve tanıtımı hazırlar." |
| ders, sınav, okul yazışması | Elif (`egitim-masasi`) | Denetim | "Elif ders ve yazışma taslağını hazırlar." |
| vakıf, dernek, yardım, bağış | Hasan (`yardim-masasi`) | Denetim | "Hasan kampanya ve teşekkür yazılarını hazırlar." |
| gelir gider, fatura, bütçe kaydı | Nur (`finans-masasi`) | Denetim | "Nur kaydı tutar ve özetler; para hareketi yapmaz." |
| sözleşme, gizlilik metni, KVKK | Faruk (`hukuk-masasi`) | Denetim | "Faruk taslağı hazırlar; avukat yerine geçmez." |
| hiçbiri | İK `masa-sablonu.md` kalıbıyla yeni masa yazar | Denetim | masayı tek cümleyle anlat |

- 2-3 iş masası başlangıçtır, üst sınır değil: ihtiyacı çoksa hepsini öner, en çok vakit alandan başlayıp sırayla kur. Bakan roller (Lale, Sina, Denetim) bu sayıya girmez.
- Hazır masayı "kurmak", `kadro.md`'ye kurulu yazmaktır (dosyası yoksa depodan kopyala). Kanal, hesap ve yayın saatini masa ilk işte öğrenir.

## Kurulum sırası
1. Hakkı profili yazar, İK'ya verir.
2. İK eşlemeyle önerir: her masanın işi, hazır mı yeni mi, kimin yapıp kimin bakacağı; kurulmayanları nedeniyle yazar.
3. Onay gelmeden hiçbir şey kurma. Onaydan sonra eşlemenin tek satırını kur (Kamil + Hilmi birlikte); bakanlarını da `kadro.md`'ye yaz. Onaylanıp henüz kurulmayanları aynı tabloya sırasıyla "sırada" yaz; öncekinin ilk işi bitince sıradakini yeniden sormadan kur (yeni oturum da buradan sürdürür). Kişi bir ad değiştirmek isterse İK profile ve o skill'in kurulu kopyasındaki `description` satırına yazar.
4. Denetim kurulum bakışını yapar (`denetim-masasi`).
5. Gerçek bir iş ver. Denetim sonuca bakar. Sıradaki masa, öncekinin ilk işi bitmeden açılmaz.
6. `gorev-takvimi.md`'ye "İki hafta bakışı" satırını 14 gün sonrasının tarihiyle yaz.

## İki hafta sonra
Tarihi gelince günün ilk işinde İK `kadro.md`'deki "son iş" sütununa ve `kayit.md`'ye bakar: hiç iş almayan masayı kapatmayı, tekrar eden ama sahibi olmayan iş için masa açmayı önerir. Onaysız değişiklik yok. Kapatmak `kadro.md`'de "kapalı" yazmaktır, dosya silinmez. Sonrası aylık kadro bakışıdır.

## Sınırlar
- Profil, Hakkı'nın "yapamayacakları" listesini ve CLAUDE.md'deki DUR listesini gevşetemez, yalnız sıkılaştırır. "Tamamen devret" cevabı merge, push, gönderme, yayınlama ya da para izni değildir.
- "Sormadan asla" satırlarını her masa işe başlarken profilden okur ve iş emrinin SINIR satırına yazar.
- Profil elle değiştirilebilir; dosya ile hafızan çelişirse dosya geçerli.

## Örnekler (uydurma)
| Kim | Söylediği | İlk kurulan | Sonra | Kurulmayan, nedeni |
|---|---|---|---|---|
| Lise kimya öğretmeni | "Akşamlarım deney föyü ve veli mesajıyla geçiyor" | Elif | - | Kamil + Hilmi: kanalı yok |
| Kırtasiye sahibi | "Dükkâna müşteri lazım, paylaşıma yetişemiyorum" | Kamil + Hilmi, Lale bakar | Nur (hesap da zorluyorsa) | Özer: firmalara satışı yok |
| Tek başına yazılımcı | "Sitemde açık kalmasından korkuyorum" | Kerem, Lale ve Sina bakar | Osman (satmaya başlayınca) | Faruk: metinleri hazır |
| Küçük çiftlik (hiçbiri uymuyor) | "Sürünün aşı ve yem takibi karışıyor" (ek soru: "Kayıtları şimdi nerede tutuyorsun?") | yeni: Sürü ve yem takibi | - | Kamil + Hilmi: satışı komşuya |
