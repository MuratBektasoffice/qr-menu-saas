# Kod Erişimi ve Projeyi Dışa Aktarma

Uygulamada değişiklik yapılmayacak. Bu plan, proje kodunu görmenin ve dışarı almanın yollarını anlatıyor.
Kod düzenleyici parolası, ZIP olarak indirme ve GitHub'a gönderme adımlarını kapsıyor.

## Kimin için
QR menü projesinin sahibi. Kodu kendi bilgisayarında ya da GitHub hesabında tutmak istiyor.

## Temel özellikler ve deneyim
- **Kod düzenleyici (VS Code) parolası:** Üst çubuktaki **Code** düğmesine basınca açılan pencerede bağlantı adresi ve parola görünür. Parolayı kopyalayıp **Open in browser** ile giriş yapılır. Bu düğme yalnızca web sürümünde vardır; mobil uygulamada kod yalnızca okunabilir. Parola görünmezse sayfayı yenileyip Code düğmesine yeniden basın.
- **ZIP olarak indirme:** Emergent'ta doğrudan ZIP indirme yoktur. Kod önce GitHub'a gönderilir, sonra GitHub'daki **Code → Download ZIP** ile indirilir.
- **GitHub'a gönderme:** Ücretli plan (Standard veya üzeri) gerekir.

## Kullanıcı akışı (GitHub → ZIP)
1. Ana sayfadaki **GitHub** seçeneğinden hesabınızı bağlayın ve izin verin.
2. Sohbet kutusundaki **Save** → **Save to Github** seçeneğine basın.
3. Hesabı seçin. Yeni bir depo oluşturun ya da var olan bir depoyu seçin (aramak için en az 3 harf yazın).
4. Bir dal (branch) seçin veya yeni bir dal oluşturun, sonra **Save to Github** düğmesine basın.
5. İsterseniz GitHub'da depoyu açıp **Code → Download ZIP** ile indirin.

Gönderirken dikkat edilecekler:
- Ajan çalışırken göndermeyin, yoksa dosyalar eksik gidebilir.
- GitHub'daki dal sizin kodunuzdan ilerideyse en güvenli seçenek **Create Branch & Push**'tur.
- Gizli ayarlar (Supabase anahtarları dahil) ve yüklü kütüphane klasörü (`node_modules`) gönderilmez. Kodu başka bir ortamda çalıştıracaksanız bu anahtarları orada yeniden girmeniz gerekir.

## Arayüz
Uygulamanın görünümü değişmeyecek.

## Uygulama aşamaları
1. **Aşama 1 (şimdi):** Yukarıdaki adımları siz uygularsınız. Kod tarafında bir değişiklik yapılmaz.
2. **Aşama 2:** Supabase projesi yeniden çalışır hale gelince gerçek menü ve sipariş baştan sona denenir.
3. **Aşama 3:** Mutfak ekranı ve sipariş takibi gibi yeni özellikler eklenir.

## Varsayımlar
- Sorudaki "$PASSWORD", kod düzenleyicinin (VS Code) giriş parolası olarak anlaşıldı.
- ZIP için GitHub üzerinden indirme yolu önerildi, çünkü Emergent'ta doğrudan ZIP indirme yok.
- Gizli anahtarlar güvenlik nedeniyle GitHub'a gönderilmez; bunu değiştirmek planın parçası değil.
