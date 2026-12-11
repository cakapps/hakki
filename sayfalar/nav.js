// Bütün sayfaların üstündeki ortak gezinme şeridi. Yeni sayfa eklenince yalnız P listesine ekle.
(()=>{
  const P=[["index.html","Ev"],["kule.html","AK Tower"],["gokdelen.html","Gökdelen"],["ofis.html","Ofis"],["masalar.html","Masalar"],["sema.html","Şema"],["acik-isler.html","Açık işler"]];
  const cur=location.pathname.split("/").pop()||"index.html";
  const s=document.createElement("style");
  s.textContent=`.cak-nav{position:sticky;top:0;z-index:50;display:flex;flex-wrap:wrap;justify-content:center;gap:2px 4px;margin:-28px -16px 22px;padding:8px 12px;
    background:#f3eee3;border-bottom:2px solid #23211d;font:600 12.5px ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:.04em}
  .cak-nav a{color:#23211d;text-decoration:none;padding:8px 10px;min-height:44px;display:inline-flex;align-items:center;border-bottom:3px solid transparent}
  .cak-nav a:hover{border-bottom-color:#cfc6b4}
  .cak-nav a[aria-current]{border-bottom-color:#a4472f}
  .cak-nav a:focus-visible{outline:2px solid #a4472f;outline-offset:2px}`;
  document.head.append(s);
  const n=document.createElement("nav");n.className="cak-nav";n.setAttribute("aria-label","Sayfalar");
  n.innerHTML=P.map(([h,t])=>`<a href="${h}"${h===cur?' aria-current="page"':""}>${t}</a>`).join("");
  document.body.prepend(n);
})();
