# Görev takvimi

Zamanlı iş, masanın kendi oturumunda oturum içi zamanlayıcıyla başlar; ajan yapar, masa denetler. Bu zamanlayıcılar Claude yeniden başlayınca silinir: kalıcı liste bu dosyadır. Masa her açılışta `CronList` ile bakar, satırı yoksa yeniden kurar. Kaçan işi Hakkı günün ilk işinde yaptırır.

| İş | Masa | Ne zaman | Kim yapar | Son çalışma |
|---|---|---|---|---|
| Trend taraması (örnek) | Kamil | Pzt, Çar, Cum 02:40 | `kamil-jr` | - |
