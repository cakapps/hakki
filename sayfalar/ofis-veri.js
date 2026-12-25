// Ofis ve Gökdelen sayfalarının ortak verisi. Ajan ya da oturum eklenince yalnız burası güncellenir.
const ROOMS=[
 {k:"ceo",c:"--c-ceo",no:"ODA 0",ad:"Hakkı'nın odası",say:"/hakki",cls:"full",
  desc:"CEO. İşi alır, odaları sırayla ya da birlikte çalıştırır, oturumlara iş dağıtır, eksik eleman varsa arşivden işe alır ya da yenisini yazar. Merge ve push için kalıcı yetkisi var; geri alınamaz işte sana sorar.",
  staff:[["Hakkı","hakki","CEO. Plan, iş dağıtımı, denetim, tek rapor. Kayıt defteri: ~/.claude/skills/hakki/kayit.md",1],
         ["Arşiv","agents-disabled","Kapalı ajanlar. Hakkı gerekince buradan işe alır."],
         ["Kayıt defteri","kayit.md","İşe alınanlar, açık işler, geri dönüş SHA'ları."]]},
 {k:"paz",c:"--c-paz",no:"ODA 1",ad:"Pazarlama ve tanıtım",say:"pazarlama masası",cls:"wide",
  desc:"Fiyat, rakipler, teklif, mağaza sayfası, lansman ve 20 tanıtım kanalı. Gönderileri taslak hazırlar, Gönder'e sen basarsın.",
  staff:[["Osman","hakem","Pazarlama masasının hakemi: üye seçer, kanıt ister, tek rapor verir.",1],
   ["Fiyatçı","founder-pricing","Van Westendorp fiyat aralığı, fiyat merdiveni."],["Finans müdürü","founder-cfo","Birim ekonomi, başa baş, nakit ihtiyacı."],
   ["Rakip avcısı","founder-competitors","Rakiplerin gerçek fiyatı ve vaadi."],["Panel","founder-consumer","Sanal alıcı paneli (100 kişi; onayla, yoksa 20)."],
   ["Pazarlamacı","founder-marketing","Mesaj, kanal planı."],["Lansmancı","founder-launch","Lansman planı ve takvimi."],["Teklifçi","founder-offer","Paywall ve açılış teklifi."],
   ["Fiyat analisti","specialized-pricing-analyst","Fiyat raporlarını sayılarla denetler."],["Mağazacı","marketing-app-store-optimizer","ASO, 5 dil mağaza sayfası, öne çıkarma başvurusu."],
   ["Büyümeci","marketing-growth-hacker","Product Hunt, build in public, çapraz tanıtım."],["Reddit'çi","marketing-reddit-community-builder","Reddit, forum, Discord/Telegram taslakları."],["SEO'cu","marketing-seo-specialist","Site SEO, teknik tarama, yapay zekâ aramasında görünme (GEO)."],["Sürümcü","engineering-mobile-release-engineer","İmza, sürüm numarası, mağaza formları; yüklemeyi kullanıcı yapar."],
   ["Geri bildirimci","product-feedback-synthesizer","Yorumları ve geri bildirimi özetler."]]},
 {k:"oyun",c:"--c-oyun",no:"ODA 2",ad:"Oyun",say:"oyun masası",cls:"wide",
  desc:"Oyun projeleri. Kod değiştirmez, öneri yazar.",
  staff:[["Selman","hakem","Oyun masasının hakemi.",1],["Oyun tasarımcısı","game-designer","Oyun döngüsü, tutunma, yeni mod."],
   ["Ekonomist","economy-designer","İpucu ve para ekonomisi, kilit noktası."],["Bölüm tasarımcısı","level-designer","Bölüm akışı, zorluk eğrisi, öğretici."],
   ["Fiyat analisti","specialized-pricing-analyst","Fiyat sorusunda pazarlamadan gelir."]]},
 {k:"fin",c:"--c-fin",no:"ODA 3",ad:"Finans",say:"finans masası",cls:"",
  desc:"Gelir gider kaydı ve özet. Yatırım tavsiyesi ve para hareketi yok.",
  staff:[["Nur","hakem","Kaydı tutturur, toplamları denetletir.",1]]},
 {k:"guv",c:"--c-guv",no:"ODA 4",ad:"Güvenlik",say:"güvenlik masası",cls:"",
  desc:"Varsayılan salt okunur. Düzelt denirse ayrı dalda.",
  staff:[["Sina","hakem","Bulguyu kodda doğrular, sır değerini yazmaz.",1],["Denetçi","security-audit","Kopyalama, source map, istemcide sır, ödeme kilidi."],
   ["Sertleştirici","security-and-hardening","OWASP, girdi, oturum, bağımlılık."],["İnceleyici","security-reviewer","oh-my-claudecode güvenlik ajanı."],["Dal kontrolü","/security-review","Bekleyen değişiklikleri tarar."],["14 açık","31 maddelik liste","Vibe coding projelerinde sık görülen açıklar."]]},
 {k:"huk",c:"--c-huk",no:"ODA 5",ad:"Hukuk",say:"hukuk masası",cls:"",
  desc:"Hukuki tavsiye değil; her çıktı avukata gider. Bilinmeyeni uydurmaz, [DOLDURULACAK] bırakır.",
  staff:[["Faruk","hakem","Önce gerçeği koddan çıkarır, KVKK'yı ekler.",1],["Uyum","legal:compliance-check","Yeni özellik, veri toplama kontrolü."],
   ["Risk","legal:legal-risk-assessment","Hukuki risk değerlendirmesi."],["Sözleşme","legal:review-contract","Sözleşme inceleme."],["NDA","legal:triage-nda","NDA ön elemesi."],
   ["Şablonlar","CC0 legal-templates","Gizlilik, kullanım şartları, çerez, DPA."]]},
 {k:"den",c:"--c-den",no:"ODA 6",ad:"Denetim",say:"denetim masası",cls:"wide",
  desc:"Baştan sona tarama: dört uzman paralel çalışır, hakem birleştirir. İstersen Cline, Kilo, Antigravity için hazır prompt verir.",
  staff:[["Zeynep","hakem","Bulguları birleştirir, kritikleri yeniden doğrular.",1],["Mimar","mimari","Mimari, kod hataları, performans, build."],
   ["Güvenlikçi","uygulama güvenliği","Sır, kimlik doğrulama, depolama, ödeme kilidi."],["Tasarım denetçisi","UX/UI + erişilebilirlik","Ekran okuyucu, kontrast, mağaza hazırlığı."],
   ["Testçi","QA","Testleri çalıştırır, kenar durumları bulur."],["Dış prompt","prompt.md","Başka araçlar için uzun denetim promptu."]]},
 {k:"tas",c:"--c-tas",no:"ODA 7",ad:"Tasarım",say:"tasarım masası",cls:"wide",
  desc:"Arayüz, marka, mağaza görselleri, erişilebilirlik, diyagram. Önce denetim ve yön önerisi; uygula denirse ayrı dalda. Uygulamalara uzaktan font ya da SDK girmez.",
  staff:[["Lale","hakem","Üye seçer, ekranda ya da kodda doğrular, tek rapor verir.",1],
   ["UI tasarımcı","design-ui-designer","Görsel sistem, bileşen, renk ve tipografi. Arşivden işe alınır."],
   ["UX mimarı","design-ux-architect","Bilgi mimarisi, akış, CSS temeli. Arşivden işe alınır."],
   ["Marka bekçisi","design-brand-guardian","Projelerin aynı aileden görünmesi. Arşivden işe alınır."],
   ["Hallmark","hallmark","Yeni sayfa ve ekran tasarımı."],["Impeccable","impeccable","Var olan ekranı cilalar."],
   ["Unslop","heydamir/unslop","AI kokan arayüzü denetleyip pas pas düzeltir."],["Diyagramcı","diagram-design","Mimari, akış, veri akışı diyagramı."],
   ["Referans kaynakları","Refero, Fontshare, 21st.dev, React Bits, Canvas UI","Stil referansı, kopya yok."],["Marka arşivi","awesome-design-md","84 markanın tasarım sistemi; \"X gibi olsun\" için."],
   ["Erişilebilirlik","Accessibility Auditor","WCAG, ekran okuyucu, kontrast."],["Eleştirmen","design:design-critique","Tasarım eleştirisi, metin, tasarım sistemi."]]},
 {k:"ig",c:"--c-ig",no:"ODA 8",ad:"Instagram",say:"instagram masası",cls:"wide",
  desc:"Hesap analizi, arşivden Reels, haftalık taslaklar, büyüme takibi. Paylaşım yalnız senin onayınla.",
  staff:[["Hilmi","hakem","Analizden paylaşıma kadar akışı yürütür.",1],["Video eleştirmeni","agent · stüdyo","Yayından önce 15 maddelik kontrol listesiyle denetler."],["Analist","profil","En çok 3 sorun, her birine düzeltme."],
   ["Arşivci","dışa aktarma","Eski hikâye ve fotoğraflardan aday seçer."],["Kurgucu","ffmpeg","Reels, hikâye, gönderi boyutları."],
   ["Metin yazarı","turkish-humanizer","Açıklama ve etiket."],["Takipçi","durum.md","Haftalık sayılar."],
   ["Stil danışmanı","stil-danismani","Lemo-Opuscar stillerinden öneri; render etmez."]]},
 {k:"yt",c:"--c-yt",no:"ODA 9",ad:"YouTube",say:"youtube masası",cls:"wide",
  desc:"Fikirden senaryoya, kurgudan Shorts'a ve izlenme verisine. Yükleme yalnız senin onayınla.",
  staff:[["Kamil","hakem","İçeriği baştan sona planlar.",1],["Video eleştirmeni","agent · stüdyo","Yayından önce 15 maddelik kontrol listesiyle denetler."],["Video yapımcısı","agent","Kodla kısa video üretir; yayınlamaz."],["Denetçi","kanal","Son videolar, 3 sorun."],["Konu avcısı","WebSearch + watch","Kanıtlı video fikri."],
   ["Senarist","senaryo","Kanca, akış, kapanış."],["Paketçi","başlık + kapak","Seçenekler."],["Kurgucu","ffmpeg","Sessizlik kesme, altyazı, Shorts."],["Takipçi","durum.md","Tıklanma ve izlenme süresi."],["yt-* seti","11 skill","Senaryo, başlık, SEO, Shorts, tutunma."],["Kırpıcı","autoclip","Uzun videodan dikey kısa video; veri gönderimi kapalı."],["Stil danışmanı","stil-danismani","Lemo-Opuscar stilleri; Render etmez."]]},
 {k:"repo",c:"--c-ekip",no:"ODA 10",ad:"İK",say:"ik masası",cls:"",
  desc:"Repo önerilerini kayıtla karşılaştırır: tekrar, lisans, güvenlik, fayda. Kurulum yalnız senin onayınla.",
  staff:[["Rasim","hakem","Kayıt tutar, karar kutusunu yönetir.",1],["Kayıt","repo-masasi/kayit.md","Kurulu, kenarda, bekleyen, elenen."]]},
 {k:"yaz",c:"--c-ekip",no:"ODA 11",ad:"Yazılım",say:"yazılım masası",cls:"",
  desc:"Kod, site, uygulama. Ayrı dalda, testle; kendi işini onaylamaz.",
  staff:[["Kerem","hakem","İş emrini yazar, sonucu denetletir.",1],["Yazılımcı","yazilimci","Tek iş emri; push etmez."]]},
 {k:"egt",c:"--c-ekip",no:"ODA 12",ad:"Eğitim",say:"eğitim masası",cls:"",
  desc:"Ders materyali, sınav taslağı, veli ve okul yazışması.",
  staff:[["Elif","hakem","Taslağı yaptırır, denetletir.",1]]},
 {k:"yar",c:"--c-ekip",no:"ODA 13",ad:"Yardım",say:"yardım masası",cls:"",
  desc:"Vakıf işleri: kampanya metni, bağışçı yazısı, kayıt özeti. Para hareketi yok.",
  staff:[["Hasan","hakem","Metni yaptırır, rakamları denetletir.",1]]},
 {k:"ekip",c:"--c-ekip",no:"KORİDOR",ad:"Ekipler (oturumlar)",say:"Hakkı iş verir",cls:"full hall",
  desc:"Her proje kendi oturumunda. Hakkı oraya iş yollar, cevabı toplar. Nokta: yeşil canlıda, mavi iş sürüyor, gri oturumu yok. (Aşağısı örnek veri.)",
  staff:[["Uygulama 1","uygulama-1","Örnek mobil uygulama.",0,"ok"],["Uygulama 2","uygulama-2","Örnek mobil uygulama.",0,"run"],
   ["Oyun 1","oyun-1","Örnek oyun.",0,"ok"],["Tanıtım sitesi","web","Örnek site.",0,"run"],
   ["Dernek sitesi","dernek-site","Örnek okul/dernek sitesi.",0,"ok"],["Eski proje","arsiv-proje","Kendi oturumu yok.",0,"off"]]}
];
function h(s){let x=2166136261;for(const ch of s){x^=ch.charCodeAt(0);x=Math.imul(x,16777619)}return x>>>0}
function avatar(name,id,color,lead){
  const r=h(id+name),skins=["var(--skin1)","var(--skin2)","var(--skin3)","var(--skin4)"],hairs=["#1d1a17","#4a2f1c","#7a5230","#b08a5a","#3b3b45","#8c8c8c"];
  const sk=skins[r%4],hc=hairs[(r>>>3)%6],hs=(r>>>6)%5,gl=((r>>>9)%5)===0,mo=(r>>>11)%3;
  const hair=[`<path d="M15 25c0-8 4-13 11-13s11 5 11 13c-3-5-6-6-11-6s-8 1-11 6z" fill="${hc}"/>`,
    `<path d="M14 27c0-10 5-15 12-15s12 5 12 15l-2-6c-3 2-6 2-10 2s-7 0-10-2z" fill="${hc}"/>`,
    `<path d="M15 24c1-7 5-11 11-11s10 4 11 11c-4-2-7-6-11-6s-7 4-11 6z" fill="${hc}"/><circle cx="26" cy="11" r="4" fill="${hc}"/>`,
    `<path d="M14 30c-1-12 4-18 12-18s13 6 12 18c-2-6-3-9-12-10-9 1-10 4-12 10z" fill="${hc}"/>`,
    `<path d="M17 20c2-5 5-7 9-7s7 2 9 7c-3-1-6-2-9-2s-6 1-9 2z" fill="${hc}"/>`][hs];
  const mouth=["M22 33q4 3 8 0","M23 33h6","M22 32q4 4 8 0"][mo];
  return `<svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="25" fill="var(${color})" opacity=".18"/>
  <path d="M8 50c2-9 9-13 18-13s16 4 18 13z" fill="var(${color})"/>
  <circle cx="26" cy="25" r="11" fill="${sk}"/>${hair}
  <circle cx="22" cy="26" r="1.4" fill="#1d1a17"/><circle cx="30" cy="26" r="1.4" fill="#1d1a17"/>
  ${gl?'<g fill="none" stroke="#1d1a17" stroke-width="1.1"><circle cx="22" cy="26" r="3"/><circle cx="30" cy="26" r="3"/><path d="M25 26h2"/></g>':''}
  <path d="${mouth}" fill="none" stroke="#5a2a1e" stroke-width="1.3" stroke-linecap="round"/>
  ${lead?`<path d="M18 13l3 4 5-6 5 6 3-4v6H18z" fill="var(--c-ceo)" stroke="#6b4d0e" stroke-width=".8"/>`:''}</svg>`;
}

// Gökdelen ve Şema'nın ortak ek birimleri (ROOMS dışında kalanlar).
const STUDIO={k:"std",c:"--c-std",ad:"Ortak stüdyo",say:"Kamil + Hilmi",desc:"YouTube ve Instagram aynı stüdyoyu kullanır: biri bir şey geliştirince öteki de kullanır.",
  staff:[["Video yapımcısı","video-yapimcisi","Kodla video üretir; yayınlamaz."],["Stil danışmanı","stil-danismani","Lemo-Opuscar stil önerisi."],
    ["İçerik yazarı","icerik-yazari","Kanca, senaryo, açıklama metni."],["Video eleştirmeni","video-elestirmeni","Yayından önce 15 maddelik kontrol listesi; ölçerek denetler."],
    ["Kaynak doğrulayıcı","kaynak-dogrulayici","Olgu, ayet ve hadis doğrulama."],["Ses ve avatar","TTS","Seçili sesler; çizgi film sunucu."]]};
const PATRON={k:"pat",c:"--c-pat",ad:"Patron",say:"son söz",desc:"İşi bir kez söyler; kararlar, onaylar ve geri alınamaz adımlar onda.",
  staff:[["Patron","kurucu","Yön verir, onaylar. Yayın, mağaza ve para işleri onun elinde.",1]]};
const ARSIV={k:"arsiv",c:"--c-huk",ad:"Bodrum: arşiv ve araçlar",say:"gerekince yukarı çıkar",desc:"Kapalı ajanlar ve paylaşılan araçlar; Hakkı ya da İK gerekince buradan işe alır.",
  staff:[["Arşiv","agents-disabled","Kapalı ajanlar."],["Ücretsiz modeller","ucretsiz","Angarya metin işi; sır ve kişi verisi gitmez."],["Kayıt defteri","kayit.md","Açık işler, kararlar, geri dönüş SHA'ları."]]};

// Gökdelen ve AK Tower'ın kat sırası, yukarıdan aşağı. tag: kimin ne yaptığı. (Global R ile çakışmasın diye IIFE.)
const PLAN=(()=>{const R=Object.fromEntries(ROOMS.map(r=>[r.k,r]));return [
  {...PATRON,roof:1,tag:"Kurucu"},
  {...R.ceo,tag:"CEO"},
  {...R.den,tag:"Komisyon"},{...R.guv,tag:"Komisyon"},{...R.huk,tag:"Komisyon"},{...R.tas,tag:"Komisyon"},
  {...R.repo,tag:"Komisyon · kadro",desc:"Repo ve ajan kadrosu: işe alma, tekrar yasağı, aylık kadro bakışı. Kurulum yalnız patronun onayıyla.",
    staff:[...R.repo.staff,["Kadro","repo-masasi/kadro.md","Kim nerede, ne iş yapar, kim kullanır."]]},
  {...STUDIO,tag:"Ortak stüdyo"},
  {...R.yt,tag:"Masa"},{...R.ig,tag:"Masa"},{...R.paz,tag:"Masa"},{...R.oyun,tag:"Masa"},{...R.fin,tag:"Masa"},
  {...R.ekip,ad:"Lobi: şubeler",tag:"Şube",lobby:1},
  {...ARSIV,base:1,tag:"Arşiv"}
];})();

// AK Tower üst durum çubuğu ve kat kartları. Canlı sunucu yok: Hakkı bu nesneyi elle günceller. Sayılar ÖRNEK.
// Şube sayıları (canlıda/sürüyor) buradan değil ROOMS içindeki ekip noktalarından hesaplanır.
// kartlar: kat anahtarı -> [etiket, yüzde] listesi (ör. kota: 5 saatlik ve 7 günlük kullanım).
const DURUM={guncel:"örnek veri",oturum:6,ajan:2,bekleyen:1,
  kartlar:{ceo:[["5s",5],["7g",23]],yt:[["örnek pilot",60]],tas:[["örnek iş",40]]}};
