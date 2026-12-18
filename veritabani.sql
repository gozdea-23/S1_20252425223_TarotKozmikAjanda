PRAGMA foreign_keys = ON;


CREATE TABLE IF NOT EXISTS kartlar (
    kart_id INTEGER PRIMARY KEY,
    ad TEXT NOT NULL UNIQUE,
    arkana_turu TEXT NOT NULL,
    seri TEXT,
    element TEXT NOT NULL,
    sayi INTEGER NOT NULL DEFAULT 0,
    enerji_yonu TEXT NOT NULL DEFAULT 'Dengeli',
    bakis_yonu TEXT NOT NULL DEFAULT 'Öne',
    semboller TEXT NOT NULL DEFAULT '',
    duz_anlam TEXT NOT NULL,
    ters_anlam TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS kullanici_profili (
    profil_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL,
    dogum_tarihi TEXT NOT NULL,
    dogum_saati TEXT,
    dogum_yeri TEXT,
    gunes_burcu TEXT NOT NULL,
    ay_burcu TEXT NOT NULL,
    yukselen_burc TEXT,
    merkur_burcu TEXT,
    venus_burcu TEXT,
    mars_burcu TEXT
);

CREATE TABLE IF NOT EXISTS desteler (
    deste_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL UNIQUE,
    tur TEXT NOT NULL,
    ters_kart_aktif INTEGER NOT NULL DEFAULT 1,
    aciklama TEXT
);

CREATE TABLE IF NOT EXISTS acilim_sablonlari (
    sablon_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL UNIQUE,
    kart_sayisi INTEGER NOT NULL,
    pozisyonlar TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS kozmik_ajanda (
    ajanda_id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarih TEXT NOT NULL UNIQUE,
    ay_burcu TEXT NOT NULL,
    ay_fazi TEXT NOT NULL,
    gokyuzu_olayi TEXT,
    niyet TEXT,
    gunluk_not TEXT
);

CREATE TABLE IF NOT EXISTS astroloji_takvimi (
    olay_id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarih TEXT NOT NULL,
    baslik TEXT NOT NULL,
    tur TEXT NOT NULL,
    burc TEXT NOT NULL,
    gezegen TEXT,
    aciklama TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS acilimlar (
    acilim_id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarih TEXT NOT NULL,
    baslik TEXT NOT NULL,
    konu_etiketi TEXT NOT NULL DEFAULT 'Genel',
    acilim_turu TEXT NOT NULL,
    deste_id INTEGER,
    soru TEXT,
    genel_yorum TEXT,
    durum TEXT NOT NULL DEFAULT 'Beklemede',
    ajanda_id INTEGER,
    FOREIGN KEY (deste_id) REFERENCES desteler(deste_id) ON DELETE SET NULL,
    FOREIGN KEY (ajanda_id) REFERENCES kozmik_ajanda(ajanda_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS acilim_kartlari (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    acilim_id INTEGER NOT NULL,
    kart_id INTEGER NOT NULL,
    sira INTEGER NOT NULL,
    pozisyon TEXT NOT NULL,
    ters_mi INTEGER NOT NULL DEFAULT 0,
    kart_rolu TEXT NOT NULL DEFAULT 'Ana Kart',
    FOREIGN KEY (acilim_id) REFERENCES acilimlar(acilim_id) ON DELETE CASCADE,
    FOREIGN KEY (kart_id) REFERENCES kartlar(kart_id) ON DELETE RESTRICT
);


INSERT OR IGNORE INTO kartlar VALUES
(0, 'Deli', 'Büyük Arkana', NULL, 'Hava', 0, 'Dışa Dönük', 'Sağa', 'uçurum, beyaz gül, köpek, güneş, bohça',
 'Sıfırdan başlayan taze bir yolculuk, kalıpları kıran spontanlık ve bilinmeyene duyulan cesur güven. Kontrolü biraz bırakıp yeni bir deneyime adım atma zamanı.',
 'Hesapsız risk alma, aceleci kararlar veya belirsizlikten duyulan korku nedeniyle ilk adımı sürekli erteleme. Ayakları yere basmadan harekete geçme uyarısı.'),
(1, 'Büyücü', 'Büyük Arkana', NULL, 'Hava', 1, 'Dışa Dönük', 'Öne', 'sonsuzluk, dört element, asa, masa, kırmızı pelerin',
 'İstediğin sonucu üretmek için gereken tüm araçlar zaten elinde. Odaklanma, irade ve net iletişimle niyetini somut gerçekliğe dönüştürebilirsin.',
 'Dağılmış odak, potansiyeli boşa harcama veya manipülatif niyetler. Bir planın eksik kalması ya da özgüven tereddüdü yüzünden girişimi yarım bırakma.'),
(2, 'Azize', 'Büyük Arkana', NULL, 'Su', 2, 'İçe Dönük', 'Öne', 'ay, iki sütun, perde, parşömen, nar',
 'Yüzeyin altında saklı kalan gerçekler ve yüksek sezgi gücü. Şu an harekete geçmekten çok gözlemlemek, sessizliği dinlemek ve iç sesine güvenmek kazandırır.',
 'İç sesini bastırıp sadece dış gürültüye kulak verme, gizlenen bir bilginin yüzeye çıkması veya duygusal kapalılık. Kendine karşı dürüst olma ihtiyacı.'),
(3, 'İmparatoriçe', 'Büyük Arkana', NULL, 'Toprak', 3, 'Birleşme', 'Öne', 'venüs, başak, şelale, on iki yıldız, yastık',
 'Üretkenlik, bereket, bakım ve estetik doyum dönemi. Ektiğin fikirlerin büyüyüp filizlendiğini, sıcaklık ve yaratıcı akışın güçlendiğini gösterir.',
 'Yaratıcı tıkanıklık, aşırı sahiplenme veya başkalarına yetişirken kendi ihtiyaçlarını ihmal etme. Sınırlarını ve öz bakımını tazeleme çağrısı.'),
(4, 'İmparator', 'Büyük Arkana', NULL, 'Ateş', 4, 'Dışa Dönük', 'Öne', 'taht, koç başı, küre, zırh, dağlar',
 'Düzen, stratejik disiplin ve sağlam sınırlar kurma gücü. Dağınık bir süreci net kurallar ve kararlı liderlikle kontrol altına alma aşaması.',
 'Katılık, aşırı kontrol tutkusu veya otorite çatışmaları. Esnemeyi reddetmek süreci tıkayabilir; yapı kurarken nefes alanı bırakmak gerekir.'),
(5, 'Aziz', 'Büyük Arkana', NULL, 'Toprak', 5, 'Birleşme', 'Öne', 'iki anahtar, sütunlar, taç, iki öğrenci',
 'Gelenek, kurumsal bilgi, rehberlik ve paylaşılan değerler. Bir mentordan öğrenmek, sağlam bir sistem içinde ilerlemek veya manevi bağlılık vurgusu.',
 'Kalıplaşmış kuralları sorgulama, kendi özgün yolunu çizme arzusu ya da dogmatik bir yaklaşımla çatışma. Alışılmışın dışına çıkma ihtiyacı.'),
(6, 'Âşıklar', 'Büyük Arkana', NULL, 'Hava', 6, 'Birleşme', 'Öne', 'melek, güneş, iki figür, ağaç, bulut',
 'Derin kalp uyumu, karşılıklı çekim ve değerlerinle örtüşen kritik bir seçim. Hem ilişkilerde bütünleşmeyi hem de net bir karar anını simgeler.',
 'İçsel kararsızlık, değer çatışması veya dengesiz bir bağ. Bir seçimden kaçınmak ya da iki uç arasında kalmak enerjini bölüyor olabilir.'),
(7, 'Savaş Arabası', 'Büyük Arkana', NULL, 'Su', 7, 'Dışa Dönük', 'Öne', 'iki sfenks, yıldızlı gölgelik, zırh, şehir',
 'İki zıt gücü tek hedefte birleştirip kararlılıkla ileri atılma. İrade, disiplin ve engelleri aşarak elde edilen net bir zafer ivmesi.',
 'Yön kaybı, aceleci öfke veya kontrolü kaybetme hissi. Frene basıp rotayı yeniden hizalamadan hızlanmak seni yorabilir.'),
(8, 'Güç', 'Büyük Arkana', NULL, 'Ateş', 8, 'Dengeli', 'Sağa', 'aslan, sonsuzluk, beyaz elbise, çiçek çelengi',
 'Kaba kuvvet yerine şefkatli sabır ve içsel cesaretle zorluğu yumuşatma. Duygularını bastırmadan olgunlukla yönetebilme kapasitesi.',
 'Öz şüphe, yorgunluk veya ani tepkisellik. Kendine fazla yükleniyor olabilirsin; gücü dışarıda değil sakinliğinde araman gerekiyor.'),
(9, 'Ermiş', 'Büyük Arkana', NULL, 'Toprak', 9, 'İçe Dönük', 'Sola', 'fener, altı köşeli yıldız, asa, karlı zirve, pelerin',
 'Gürültüden bilinçli geri çekilme, derin içe bakış ve kendi hakikatini bulma süreci. Dış onay aramadan tek başına netlik kazanma zamanı.',
 'Sağlıklı yalnızlığın aşırı izolasyona dönüşmesi, içine kapanma veya duyman gereken gerçeği görmezden gelme. Kapıyı az da olsa aralama vakti.'),
(10, 'Kader Çarkı', 'Büyük Arkana', NULL, 'Ateş', 10, 'Dışa Dönük', 'Öne', 'çark, dört canlı, kitaplar, bulutlar, yılan',
 'Beklenmedik dönüm noktası, hızlanan döngüler ve şanslı eşzamanlılıklar. Hayatın ritmi değişirken akışa uyum sağlayan taraf avantaj kazanır.',
 'Değişime direnme, tekrar eden eski döngülerde takılı kalma veya geçici aksaklıklar. Kontrol edemediğin şartları zorlamak yerine stratejini güncelle.'),
(11, 'Adalet', 'Büyük Arkana', NULL, 'Hava', 11, 'Dengeli', 'Öne', 'terazi, kılıç, sütunlar, kırmızı pelerin',
 'Dürüstlük, sebep-sonuç dengesi ve nesnel kararlar. Geçmiş eylemlerin hak edilen karşılığını bulduğu, şeffaflık ve netlik getiren bir evre.',
 'Tek taraflı bakış, sorumluluktan kaçma veya dengesiz bir anlaşma. Duygusal önyargıları kenara bırakıp olgulara bakmak gerekiyor.'),
(12, 'Asılan Adam', 'Büyük Arkana', NULL, 'Su', 12, 'İçe Dönük', 'Öne', 'hale, ağaç, ters figür, ip',
 'Bilinçli bir duraklama ve olaya tamamen farklı bir açıdan bakma gerekliliği. Şu an zorlamak sonuç vermez; bekleyiş aslında bir perspektif dönüşümüdür.',
 'Gereksiz oyalanma, kendini feda etme döngüsü veya artık zamanı dolmuş bir duruma inatla tutunma. Askıda kalmayı bırakıp karar alma zamanı.'),
(13, 'Ölüm', 'Büyük Arkana', NULL, 'Su', 13, 'Ayrışma', 'Sağa', 'beyaz at, siyah bayrak, doğan güneş, nehir, zırh',
 'İşlevini tamamlamış bir dönemin kesin kapanışı ve köklü yenilenme. Eski kabuk bırakıldığında yeni bir başlangıç için doğal alan açılır.',
 'Bitmiş bir süreci uzatma, değişim korkusu ve geçmişe tutunma yüzünden yaşanan ağırlaşma. Bırakmayı kabullendiğinde yükün hafifler.'),
(14, 'Denge', 'Büyük Arkana', NULL, 'Ateş', 14, 'Dengeli', 'Sağa', 'melek, iki kupa, su, güneş, patika',
 'Zıt uçları uyumla harmanlama, sabırlı iyileşme ve ölçülü ilerleyiş. Acele etmeden doğru karışımı bulduğunda iç huzurun belirginleşir.',
 'Aşırılık, sabırsızlık veya içsel uyumsuzluk. Ya hep ya hiç yaklaşımından çıkıp orta yolu yeniden kurman gerekiyor.'),
(15, 'Şeytan', 'Büyük Arkana', NULL, 'Toprak', 15, 'İçe Dönük', 'Öne', 'zincir, meşale, iki figür, siyah zemin',
 'Bağımlılık yaratan alışkanlıklar, yoğun tutku veya seni bağlayan görünmez korkular. Zincirlerin aslında gevşek olduğunu fark ettiğin an özgürlük başlar.',
 'Sınırlayıcı bir bağdan uyanış, eski bir kalıbı kırma cesareti ve kontrolü geri alma. Gölgelerinle yüzleşip hafiflemeye başlama süreci.'),
(16, 'Kule', 'Büyük Arkana', NULL, 'Ateş', 16, 'Ayrışma', 'Öne', 'yıldırım, taç, ateş, yıkılan kule, bulut',
 'Çürük temellerin ani bir farkındalık veya olayla sarsılması. İlk anda şok edici olsa da sahte yapıyı temizleyip gerçek zemin açar.',
 'Kaçınılmaz değişimi erteleme, içeride biriken gerilim veya sarsıntıyı daha yumuşak atlatma. Eski yapıyı kendi elinle yenilemek krizi küçültür.'),
(17, 'Yıldız', 'Büyük Arkana', NULL, 'Hava', 17, 'Birleşme', 'Sola', 'sekiz yıldız, su testileri, havuz, ağaç, kuş',
 'Zorlu bir sürecin ardından gelen duru umut, şifa ve ilham. Kendinle barıştığın, geleceğe sakin bir inançla baktığın berrak bir nefes alanı.',
 'Umutsuzluk, tükenmişlik veya ilham kaybı. İnancını dış koşullara bağlamak yerine içindeki küçük ışığı yeniden besleme vakti.'),
(18, 'Ay', 'Büyük Arkana', NULL, 'Su', 18, 'İçe Dönük', 'Öne', 'ay, iki kule, kurt, köpek, kerevit, patika',
 'Bilinçaltı hareketliliği, yoğun rüyalar ve henüz netleşmemiş gölgeler. Gördüğün her şey göründüğü gibi olmayabilir; kesin hüküm için sisin dağılmasını bekle.',
 'Kafa karışıklığının yavaş yavaş çözülmesi, gizli bir korkunun açığa çıkması veya kuruntuları geride bırakma. Gerçeklerle kurguyu ayırma zamanı.'),
(19, 'Güneş', 'Büyük Arkana', NULL, 'Ateş', 19, 'Dışa Dönük', 'Öne', 'güneş, ayçiçekleri, beyaz at, kırmızı bayrak, çocuk',
 'Tam berraklık, sıcaklık, görünür başarı ve içten neşe. Gölgelerin dağıldığı, enerjinin açıkça parladığı ve sonuçların yüz güldürdüğü bir dönem.',
 'Geçici özgüven düşüşü, başarının tadını çıkarmakta zorlanma veya aşırı iyimserlik yüzünden detayı atlama. Işık hâlâ orada, sadece bulut geçiyor.'),
(20, 'Mahkeme', 'Büyük Arkana', NULL, 'Ateş', 20, 'Birleşme', 'Öne', 'melek, borazan, yükselen figürler, deniz, dağlar',
 'Büyük bir uyanış, geçmişi affedip yeni bir çağrıya yanıt verme. Eski derslerin birleşerek seni bir üst aşamaya taşıdığı net hesaplaşma anı.',
 'Kendini acımasızca yargılama, geçmiş pişmanlıklarda takılma veya gelen fırsatı duymazdan gelme. Özeleştiriyi yapıcı bir karara dönüştür.'),
(21, 'Dünya', 'Büyük Arkana', NULL, 'Toprak', 21, 'Birleşme', 'Sola', 'defne çelengi, iki asa, dört sembol, dans eden figür',
 'Büyük bir döngünün başarıyla tamamlanması, bütünlük ve hak edilmiş ödül. Bir bölümü gururla kapatıp daha geniş bir ufka hazırlanıyorsun.',
 'Son adımda yarım kalan işler, kapanışı geciktirme veya eksik hissetme. Yeni bir şeye geçmeden önce açık kalan son halkayı tamamla.'),

-- DEĞNEK SERİSİ (ATEŞ: 22 - 35)
(22, 'Değnek Ası', 'Küçük Arkana', 'Değnek', 'Ateş', 1, 'Dışa Dönük', 'Sağa', 'buluttan el, filizlenen değnek, kale, dağlar',
 'Ani bir ilham kıvılcımı, yüksek motivasyon ve yeni bir girişim tutkusu. Harekete geçmek için güçlü ve taze bir ateş enerjisi.',
 'Geciken başlangıç, hevesin hızla sönmesi veya yönsüz sabırsızlık. Fikrini somut bir ilk adıma indirmeden dağılma riski.'),
(23, 'Değnek İkilisi', 'Küçük Arkana', 'Değnek', 'Ateş', 2, 'Dışa Dönük', 'Sağa', 'küre, iki değnek, kale duvarı, deniz',
 'Büyük resmi görüp ufka bakma, gelecek planlama ve konfor alanının ötesini seçme aşaması. Cesur bir strateji belirleme zamanı.',
 'Bilinmeyenden çekinip güvenli alanda kalma veya plansız hareket etme. Kararsızlık seni potansiyel büyümeden uzak tutabilir.'),
(24, 'Değnek Üçlüsü', 'Küçük Arkana', 'Değnek', 'Ateş', 3, 'Dışa Dönük', 'Sağa', 'üç değnek, gemiler, deniz, sarı gökyüzü',
 'Attığın adımların ilk meyveleri ufukta beliriyor. Genişleme, uzak bağlantılar ve uzun vadeli vizyonun karşılık bulması.',
 'Beklentilerin gecikmesi, öngörülemeyen pürüzler veya fazla küçük düşünme. Stratejini gözden geçirip sabırla revize et.'),
(25, 'Değnek Dörtlüsü', 'Küçük Arkana', 'Değnek', 'Ateş', 4, 'Birleşme', 'Öne', 'dört değnek, çiçek çelengi, kale, kutlama',
 'Huzurlu bir kutlama, güvenli zemin ve paylaşılan sevinç. Bir dönüm noktasının tadını çıkarıp sevdiklerinle istikrar kurma anı.',
 'Geçici huzursuzluk, ev içi küçük gerilimler veya kutlamayı erteleme. Temeldeki destek duruyor, sadece iletişimde netlik gerek.'),
(26, 'Değnek Beşlisi', 'Küçük Arkana', 'Değnek', 'Ateş', 5, 'Ayrışma', 'Öne', 'beş değnek, beş figür, hareketli kalabalık',
 'Rekabet, fikir çatışması ve herkesin aynı anda konuştuğu gürültülü bir ortam. Yapıcı yönetilirse yaratıcı kıvılcım çıkarabilir.',
 'Gereksiz tartışmadan uzaklaşma, içsel çatışmayı bastırma veya uzlaşma arayışı. Enerjini kavgaya değil çözüme yönlendir.'),
(27, 'Değnek Altılısı', 'Küçük Arkana', 'Değnek', 'Ateş', 6, 'Dışa Dönük', 'Sola', 'beyaz at, defne tacı, altı değnek, kalabalık',
 'Görünür başarı, takdir görme ve emeklerinin karşılığını gururla alma. Özgüvenin yükseldiği, destekleyici bir zafer anı.',
 'Dış onaya aşırı bağımlılık, egosal kırılganlık veya hak edilen takdirin gecikmesi. Kendi değerini başkalarının alkışıyla ölçme.'),
(28, 'Değnek Yedilisi', 'Küçük Arkana', 'Değnek', 'Ateş', 7, 'Dışa Dönük', 'Sola', 'yedi değnek, tepe, savunan figür',
 'Kazandığın konumu ve sınırlarını kararlılıkla savunma. Baskı olsa da yüksek zeminde duran sensin; pes etmemek kazandırır.',
 'Savunmada kalmaktan yorulma, geri adım atma eğilimi veya her eleştiriyi saldırı gibi algılama. Hangi mücadelenin buna değdiğini seç.'),
(29, 'Değnek Sekizlisi', 'Küçük Arkana', 'Değnek', 'Ateş', 8, 'Dışa Dönük', 'Sağa', 'havada sekiz değnek, açık gökyüzü, nehir',
 'Hızlı gelişmeler, beklenen haberlerin peş peşe gelmesi ve engellerin kalkması. Akış hızlanıyor, karar vermekte gecikme.',
 'İletişim aksaklıkları, acelecilik yüzünden yanlış anlaşılma veya sürecin aniden yavaşlaması. Hız yerine doğruluğu seç.'),
(30, 'Değnek Dokuzlusu', 'Küçük Arkana', 'Değnek', 'Ateş', 9, 'İçe Dönük', 'Sola', 'dokuz değnek, sargılı baş, duvar',
 'Yorgun ama dimdik ayakta kalma, geçmiş deneyimlerden gelen temkinlilik. Bitiş çizgisine çok yaklaştın, son dayanıklılık testi.',
 'Aşırı şüphecilik, eski yaralar yüzünden herkese duvar örme veya tükenmişlik. Yardım kabul etmek zayıflık değil nefes alanıdır.'),
(31, 'Değnek Onlusu', 'Küçük Arkana', 'Değnek', 'Ateş', 10, 'İçe Dönük', 'Sağa', 'on değnek, eğilmiş figür, uzak kasaba',
 'Omuzlarına fazla sorumluluk almanın getirdiği ağır yük. Hedefe yakınsın ama her şeyi tek başına taşımak önünü görmeni zorlaştırıyor.',
 'Gereksiz yükleri bırakma, görev paylaşımı yapma veya artık taşıyamama noktasına gelme. Neyin gerçekten senin sorumluluğun olduğunu ayır.'),
(32, 'Değnek Prensi', 'Küçük Arkana', 'Değnek', 'Ateş', 11, 'Dışa Dönük', 'Sola', 'tek değnek, çöl, kertenkele desenli tunik',
 'Meraklı bir keşif ruhu, heyecanlı haberler ve yeni bir alana hevesle adım atma. Öğrenmeye ve denemeye açık canlı bir başlangıç.',
 'Maymun iştahlılık, fikri yarıda bırakma veya sabırsız çıkışlar. Heyecanını küçük ama tutarlı bir plana bağla.'),
(33, 'Değnek Şövalyesi', 'Küçük Arkana', 'Değnek', 'Ateş', 12, 'Dışa Dönük', 'Sağa', 'şaha kalkan at, zırh, piramitler, ateş tüyleri',
 'Tutkulu, cesur ve hızlı bir atılım enerjisi. Risk almaktan çekinmeden hedefin üstüne giden dinamik bir hareket dönemi.',
 'Dürtüsel davranışlar, plan yapmadan atlama veya saman alevi gibi hızla sönen öfke/heves. Hızını stratejiyle dengele.'),
(34, 'Değnek Kraliçesi', 'Küçük Arkana', 'Değnek', 'Ateş', 13, 'Dışa Dönük', 'Öne', 'ayçiçeği, siyah kedi, aslanlı taht, değnek',
 'Karizmatik özgüven, sıcak liderlik ve kendi ışığından çekinmeden var olma. Hem yaratıcı hem bağımsız, dikkat çeken güçlü bir duruş.',
 'Kıskançlık, özgüven dalgalanması veya fazla baskın tavırlar. Işığını başkalarıyla kıyaslamadan kendi merkezinde tut.'),
(35, 'Değnek Kralı', 'Küçük Arkana', 'Değnek', 'Ateş', 14, 'Dışa Dönük', 'Sağa', 'taht, kertenkele, taç, aslan, değnek',
 'Büyük vizyon, olgun liderlik ve ilham veren kararlılık. Bir projeyi veya hayat alanını cesurca yönetip başkalarına da yön verme gücü.',
 'Sabırsız otorite, aşırı inatçılık veya gerçekçi olmayan beklentiler. Vizyonunu empatiyle birleştirdiğinde çok daha etkili olur.'),

-- KUPA SERİSİ (SU: 36 - 49)
(36, 'Kupa Ası', 'Küçük Arkana', 'Kupa', 'Su', 1, 'Birleşme', 'Öne', 'buluttan el, taşan kupa, güvercin, nilüfer',
 'Taze bir duygusal başlangıç, kalbin açılması, sevgi ve derin şefkat akışı. Ruhunu besleyen yeni bir bağ veya ilham dalgası.',
 'Duyguları bastırma, kırılma korkusuyla kalbi kapatma veya tek taraflı duygusal çaba. Önce kendi duygusal kabını doldurman gerekiyor.'),
(37, 'Kupa İkilisi', 'Küçük Arkana', 'Kupa', 'Su', 2, 'Birleşme', 'Öne', 'iki figür, iki kupa, aslan başlı asa, kanatlar',
 'Karşılıklı çekim, eşit emek, samimi uzlaşma ve kalpten ortaklık. İki tarafın birbirini gerçekten duyduğu dengeli bir birleşme.',
 'İletişim kopukluğu, dengesiz beklenti veya duygusal mesafe. Küçük bir kırgınlık büyümeden açık ve yumuşak konuşmak fayda sağlar.'),
(38, 'Kupa Üçlüsü', 'Küçük Arkana', 'Kupa', 'Su', 3, 'Birleşme', 'Öne', 'üç figür, kaldırılan kupalar, meyveler, dans',
 'Dostluk, sosyal destek, birlikte kutlama ve neşeli paylaşım. Çevrendeki insanlarla bağ kurmak ruh hâlini belirgin biçimde yükseltir.',
 'Sosyal yorgunluk, dedikodu veya gruba uyum uğruna kendini ihmal etme. Kimin yanında gerçekten rahat hissettiğini fark et.'),
(39, 'Kupa Dörtlüsü', 'Küçük Arkana', 'Kupa', 'Su', 4, 'İçe Dönük', 'Sağa', 'ağaç altı, üç kupa, buluttan uzanan kupa',
 'Duygusal bıkkınlık, içe kapanma ve önüne uzatılan yeni fırsatı fark edememe hâli. Biraz mola iyi gelir ama küskünlükte takılı kalma.',
 'Durgunluktan uyanış, yeni bir seçeneğe gözünü açma ve yeniden merak duyma. Eski hayal kırıklığını bırakıp önüne bakmaya başlıyorsun.'),
(40, 'Kupa Beşlisi', 'Küçük Arkana', 'Kupa', 'Su', 5, 'Ayrışma', 'Sola', 'siyah pelerin, dökülen üç kupa, dik iki kupa, köprü',
 'Kayba, pişmanlığa ve dökülenlere odaklanan hüzün dönemi. Oysa arkanda hâlâ sağlam duran iki kupa ve karşıya geçecek bir köprü var.',
 'Yas sürecinden çıkış, kabullenme ve elde kalanlara yeniden değer verme. Geçmişin ağırlığı hafifleyip umut yeniden görünür oluyor.'),
(41, 'Kupa Altılısı', 'Küçük Arkana', 'Kupa', 'Su', 6, 'Birleşme', 'Sağa', 'çiçekli altı kupa, iki çocuk, eski evler',
 'Sıcak nostalji, çocukluk anıları, masumiyet ve geçmişten gelen tatlı bir bağ. Eski bir kişi, alışkanlık veya güvenli his yeniden gündeme gelebilir.',
 'Geçmişi fazla idealize etme, eski anılarda takılı kalıp bugünü kaçırma. Hatıralara gülümse ama adımlarını şimdiki zamana at.'),
(42, 'Kupa Yedilisi', 'Küçük Arkana', 'Kupa', 'Su', 7, 'İçe Dönük', 'Sağa', 'bulutlar, yedi kupa, kale, mücevher, ejderha',
 'Zengin hayal gücü ve çok sayıda seçenek ama hangisinin gerçekçi olduğu belirsiz. Parlak illüzyonlara kapılmadan tek bir somut hedef seç.',
 'Sis dağılıyor, hayal ile gerçeği ayırıp net bir karara odaklanıyorsun. Dağınık arzuları eleyip uygulanabilir olana yönelme vakti.'),
(43, 'Kupa Sekizlisi', 'Küçük Arkana', 'Kupa', 'Su', 8, 'Ayrışma', 'Sağa', 'ay, sekiz kupa, sırtı dönük figür, dağlar',
 'Artık duygusal olarak beslemeyen bir durumdan bilinçli ve olgun bir yürüyüp gidiş. Eksik bir şeyi bırakıp daha derin bir anlam arama cesareti.',
 'Gitmek ile kalmak arasında sıkışma, belirsizlik korkusuyla eski alışkanlığa dönme. Kalbini doyurmayan yerde sırf tanıdık diye kalıp kalmadığını sorgula.'),
(44, 'Kupa Dokuzlusu', 'Küçük Arkana', 'Kupa', 'Su', 9, 'Dengeli', 'Öne', 'dokuz kupa, kolları kavuşmuş figür, mavi perde',
 'Dilek kartı: kişisel tatmin, keyif, şükran ve duygusal konfor. Kendi emeğinle kurduğun güzel sonuçların tadını çıkarma zamanı.',
 'Yüzeysel doyum, dışarıdan iyi görünüp içeride boşluk hissetme veya aşırıya kaçma. Gerçekten neyin seni mutlu ettiğine dürüstçe bak.'),
(45, 'Kupa Onlusu', 'Küçük Arkana', 'Kupa', 'Su', 10, 'Birleşme', 'Öne', 'gökkuşağı, on kupa, aile, nehir, yeşil tepe',
 'Kalıcı duygusal huzur, aidiyet, aile/çevre uyumu ve kalbin evinde hissetmesi. Uzun vadeli tatmin ve samimi mutluluk enerjisi.',
 'İdeal tablo ile gerçeklik arasında küçük sürtüşmeler, ifade edilmemiş beklentiler. Mükemmellik aramak yerine samimi paylaşıma dön.'),
(46, 'Kupa Prensi', 'Küçük Arkana', 'Kupa', 'Su', 11, 'Birleşme', 'Sağa', 'kupa içindeki balık, deniz, mavi tunik',
 'Nazik bir duygusal haber, yaratıcı ilham ve kalpten gelen tatlı bir jest. Hassasiyetini ve hayal gücünü açık tutmanın ödüllendirildiği an.',
 'Aşırı alınganlık, gerçeklerden kaçış veya duygusal olgunluk eksikliği. Kırılganlığını saklamak yerine sakin ve açık biçimde ifade et.'),
(47, 'Kupa Şövalyesi', 'Küçük Arkana', 'Kupa', 'Su', 12, 'Birleşme', 'Sağa', 'beyaz at, kanatlı miğfer, kupa, nehir',
 'Romantik, zarif ve kalpten gelen bir yaklaşım, teklif veya sanatsal arayış. İnce düşünülmüş adımlar ve duygusal dürüstlük öne çıkıyor.',
 'Tutarsız ruh hâli, gerçekçi olmayan hayaller veya sözde kalıp eyleme geçmeyen vaatler. Çekicilik kadar tutarlılığa da dikkat et.'),
(48, 'Kupa Kraliçesi', 'Küçük Arkana', 'Kupa', 'Su', 13, 'İçe Dönük', 'Sola', 'süslü kupa, deniz kıyısı, taht, melek oymaları',
 'Derin empati, sakin sezgi ve şefkatli duygusal olgunluk. Hem kendini hem karşındakini yargılamadan okuyabildiğin bilge bir kalp hâli.',
 'Başkalarının duygularını fazla üstlenme, sınır kaybı veya içe gömülen hassasiyet. Empatini korurken kendi duygusal sınırını çiz.'),
(49, 'Kupa Kralı', 'Küçük Arkana', 'Kupa', 'Su', 14, 'Dengeli', 'Öne', 'dalgalı deniz, taht, kupa, gemi, balık kolyesi',
 'Duygusal ustalık, fırtınada bile sakin kalan diplomasi ve güven veren bilgelik. Hislerinle aklını dengede tutarak olgun liderlik sergiliyorsun.',
 'Duyguları soğuk bir maskenin ardına gizleme, pasif agresiflik veya içsel dalgalanma. Kontrolü kaybetmekten korkmadan açık olmak rahatlatır.'),

-- KILIÇ SERİSİ (HAVA: 50 - 63)
(50, 'Kılıç Ası', 'Küçük Arkana', 'Kılıç', 'Hava', 1, 'Dışa Dönük', 'Öne', 'buluttan el, kılıç, taç, zeytin dalı, dağlar',
 'Keskin zihinsel berraklık, gerçeğin netleşmesi ve yeni bir fikir zaferi. Kafa karışıklığını tek hamlede kesip atan açık bir karar anı.',
 'Bulanık düşünce, yanlış iletişim veya aceleyle söylenen kırıcı sözler. Konuşmadan ve karar vermeden önce bilgileri iki kez doğrula.'),
(51, 'Kılıç İkilisi', 'Küçük Arkana', 'Kılıç', 'Hava', 2, 'İçe Dönük', 'Öne', 'göz bağı, çapraz iki kılıç, hilal, sakin deniz',
 'Zor bir karar önünde duraklama, zihni koruma amaçlı duygusal erteleme. Göz bağını çıkarıp seçeneklere bakmadan düğüm çözülmeyecek.',
 'Sıkışmışlıktan çıkış, bilgi eksikliğinin giderilmesi ama karar stresi. Mükemmel seçenek olmasa bile net bir adım atmak seni rahatlatır.'),
(52, 'Kılıç Üçlüsü', 'Küçük Arkana', 'Kılıç', 'Hava', 3, 'Ayrışma', 'Öne', 'kalp, üç kılıç, yağmur, gri bulutlar',
 'Açık bir hayal kırıklığı, kırıcı bir gerçek veya duygusal sızı. Acı verse de bu yüzleşme seni yanılsamalardan kurtarıp netleştirir.',
 'Kalp kırıklığından iyileşme, acı sözleri geride bırakma ve affetmeye yaklaşma. Eski yarayı kurcalamayı bıraktığında iyileşme hızlanır.'),
(53, 'Kılıç Dörtlüsü', 'Küçük Arkana', 'Kılıç', 'Hava', 4, 'İçe Dönük', 'Sola', 'vitray pencere, yatan figür, dört kılıç',
 'Zihinsel dinlenme, bilinçli mola ve enerjiyi toplama ihtiyacı. Şu an savaşma değil, sessizce toparlanıp kafayı boşaltma vakti.',
 'Dinlenmeyi reddetmekten gelen tükenmişlik ya da uzun bir durgunluğun ardından yeniden harekete geçme zamanı. Zihnini fazla zorlama.'),
(54, 'Kılıç Beşlisi', 'Küçük Arkana', 'Kılıç', 'Hava', 5, 'Ayrışma', 'Sağa', 'beş kılıç, uzaklaşan figürler, fırtınalı gök',
 'Haklı çıkmak uğruna ilişkiyi veya huzuru zedeleyen yıpratıcı bir tartışma. Kazanmış gibi görünsen de bedeli ağır olabilir; stratejik ol.',
 'Gerginliği sonlandırma, ego savaşından çekilme ve barışçıl kapanış arayışı. Her tartışmaya girmemek bazen en büyük kazançtır.'),
(55, 'Kılıç Altılısı', 'Küçük Arkana', 'Kılıç', 'Hava', 6, 'Ayrışma', 'Sağa', 'sandal, altı kılıç, sakin su, dalgalı su',
 'Çalkantılı bir dönemden daha sakin sulara doğru geçiş. Biraz burukluk taşısa da arkada bıraktığın gerilimden uzaklaşıp iyileşmeye gidiyorsun.',
 'Geçişe direnme, eski bagajı yanında taşımaya devam etme veya geciken taşınma/değişim. İleri gitmek için eski yükten vazgeçmek şart.'),
(56, 'Kılıç Yedilisi', 'Küçük Arkana', 'Kılıç', 'Hava', 7, 'İçe Dönük', 'Sağa', 'beş kılıç taşıyan figür, çadırlar, geriye bakış',
 'Kurnaz strateji, sessizce kendi planını yürütme veya açık edilmeyen bir niyet. Hem kendi sınırlarını akıllıca koru hem çevrendeki şeffaflığı kontrol et.',
 'Saklanan bir durumun açığa çıkması, vicdan muhasebesi veya kestirme yolların işe yaramaması. Açık ve net stratejiye dönme zamanı.'),
(57, 'Kılıç Sekizlisi', 'Küçük Arkana', 'Kılıç', 'Hava', 8, 'İçe Dönük', 'Öne', 'göz bağı, sekiz kılıç, gevşek bağlar, çamurlu zemin',
 'Çaresizlik ve sıkışmışlık hissi ama engellerin çoğu zihinsel kurgulardan kaynaklanıyor. Kendi düşüncelerine dışarıdan baktığında çıkış yolunu göreceksin.',
 'Zihinsel zincirlerden kurtulma, özgüveni geri kazanma ve yeni seçenekleri fark etme. Kurban psikolojisinden çıkıp kontrolü ele alıyorsun.'),
(58, 'Kılıç Dokuzlusu', 'Küçük Arkana', 'Kılıç', 'Hava', 9, 'İçe Dönük', 'Öne', 'dokuz kılıç, siyah zemin, yatakta figür, yıldızlı örtü',
 'Gece büyüyen kaygılar, aşırı düşünme ve zihinsel yorgunluk. Korkuların çoğu gerçekte olduğundan çok daha büyük görünüyor; düşüncelerini kâğıda döküp sadeleştir.',
 'Kaygı döngüsünün kırılması, rahatlama arayışı ve gerçekçi bakışa dönüş. İçinde tuttuğun endişeyi güvendiğin biriyle veya günlükle paylaşmak iyi gelir.'),
(59, 'Kılıç Onlusu', 'Küçük Arkana', 'Kılıç', 'Hava', 10, 'Ayrışma', 'Sağa', 'on kılıç, karanlık gök, ufukta doğan güneş',
 'Zorlayıcı ve yorucu bir sürecin kesin bitişi. En ağır nokta artık geride kalıyor; ufuktaki sarı ışık yeni bir günün başladığını haber veriyor.',
 'Krizin ardından toparlanma, en kötüsünü atlatma ve yeniden ayağa kalkma. Eski hayal kırıklığının seni tanımlamasına artık izin vermiyorsun.'),
(60, 'Kılıç Prensi', 'Küçük Arkana', 'Kılıç', 'Hava', 11, 'Dışa Dönük', 'Sola', 'havada kılıç, rüzgârlı bulutlar, kuşlar',
 'Keskin merak, hızlı öğrenme, gözlem gücü ve yeni fikirler. Gerçeği araştıran, uyanık ve analitik bir zihin enerjisi.',
 'Dedikodu, düşünmeden konuşma veya her şeyi fazla analiz edip savunmaya geçme. Merakını yapıcı araştırmaya yönlendir.'),
(61, 'Kılıç Şövalyesi', 'Küçük Arkana', 'Kılıç', 'Hava', 12, 'Dışa Dönük', 'Sola', 'dörtnala beyaz at, kılıç, fırtına bulutları',
 'Hızlı düşünce, doğrudan iletişim ve hedefe ok gibi yönelen kararlılık. Meseleyi dolandırmadan çözme cesareti ve yüksek zihinsel tempo.',
 'Acelecilik, sabırsız kırıcılık veya detayları atlayıp duvara çarpma riski. Bir nefes alıp sözlerinin etkisini tartmak kazandırır.'),
(62, 'Kılıç Kraliçesi', 'Küçük Arkana', 'Kılıç', 'Hava', 13, 'Dengeli', 'Sağa', 'dik kılıç, taş taht, tek kuş, açık gökyüzü',
 'Bağımsız akıl, net sınırlar, deneyime dayalı dürüstlük ve keskin sezgi. Duygularla manipüle olmadan gerçeği olduğu gibi görüp ifade ediyorsun.',
 'Aşırı soğukluk, geçmiş kırgınlıklar yüzünden fazla eleştirel olma. Netliğini korurken merhameti tamamen kapatma.'),
(63, 'Kılıç Kralı', 'Küçük Arkana', 'Kılıç', 'Hava', 14, 'Dengeli', 'Öne', 'taht, dik kılıç, kelebekler, bulutlar',
 'Yüksek entelektüel güç, stratejik akıl ve tarafsız adalet. Karmaşık meseleleri soğukkanlılık, mantık ve sağlam ilkelerle çözme aşaması.',
 'Katı mantıkçılık, duygusuz yargı veya bilgiyi güç gösterisine çevirme. Akıl ve ahlaki dengeyi birlikte tutmak seni yüceltir.'),

-- TILSIM SERİSİ (TOPRAK: 64 - 77)
(64, 'Tılsım Ası', 'Küçük Arkana', 'Tılsım', 'Toprak', 1, 'Dışa Dönük', 'Öne', 'buluttan el, altın tılsım, çiçekli bahçe, kemer',
 'Somut bir fırsat, maddi veya akademik sağlam başlangıç ve kalıcı değer tohumu. Uzun vadede büyüyecek gerçekçi bir kapı açılıyor.',
 'Kaçırılan fırsat, plansız harcama veya iyi fikrin somut adıma dökülememesi. Detayları ve bütçeyi netleştirip yeniden değerlendir.'),
(65, 'Tılsım İkilisi', 'Küçük Arkana', 'Tılsım', 'Toprak', 2, 'Dengeli', 'Öne', 'iki tılsım, sonsuzluk bağı, dalgalı gemiler',
 'Birden fazla sorumluluğu esneklikle dengeleme ve değişen tempoya uyum sağlama. Öncelik sıralaması yaptığın sürece akışı başarıyla yönetirsin.',
 'Zaman yönetiminde zorlanma, aşırı dağılma veya her işe aynı anda yetişmeye çalışıp yorulma. Bir iki gereksiz yükü ele.'),
(66, 'Tılsım Üçlüsü', 'Küçük Arkana', 'Tılsım', 'Toprak', 3, 'Birleşme', 'Sağa', 'üç tılsım, katedral kemeri, zanaatkâr, plan kâğıdı',
 'Ustalık, kaliteli işçilik ve uyumlu ekip çalışması. Detaylara verdiğin özenin ve emeğinin başkaları tarafından da fark edilip takdir edilmesi.',
 'Uyumsuz iş bölümü, motivasyon eksikliği veya kaliteden ödün verme. Kendi standartlarını koruyup iletişimi netleştir.'),
(67, 'Tılsım Dörtlüsü', 'Küçük Arkana', 'Tılsım', 'Toprak', 4, 'İçe Dönük', 'Öne', 'dört tılsım, taç, şehir manzarası',
 'Kaynakları koruma, güvenlik ihtiyacı ve dikkatli birikim. Sağlam durmak iyidir ama fazla sıkı tutunmak yeni akışı engelleyebilir.',
 'Aşırı kontrol veya kayıp korkusunun gevşemesi ya da tam tersi dikkatsiz harcama. Güvenlik ile esneklik arasında sağlıklı ölçü kur.'),
(68, 'Tılsım Beşlisi', 'Küçük Arkana', 'Tılsım', 'Toprak', 5, 'Ayrışma', 'Sola', 'kar fırtınası, vitray pencere, iki figür, beş tılsım',
 'Geçici darlık, yalnızlık hissi veya destekten uzak kalma kaygısı. Oysa hemen yanında sıcak ışık ve yardım imkânı var; gururu bırakıp destek iste.',
 'Zorlu bir maddi veya moral sürecin ardından toparlanma, çıkış yolu bulma. İşler yavaş yavaş yeniden düzene giriyor.'),
(69, 'Tılsım Altılısı', 'Küçük Arkana', 'Tılsım', 'Toprak', 6, 'Birleşme', 'Öne', 'terazi, altı tılsım, cömert figür, iki kişi',
 'Alma-verme dengesi, cömert paylaşım ve zamanında gelen destek. Hem bilgi/emek paylaşmak hem hak ettiğin karşılığı almak için uyumlu bir dönem.',
 'Tek taraflı fedakârlık, karşılıksız emek veya koşullu destek. Kimlere ne kadar enerji verdiğini terazide yeniden ölç.'),
(70, 'Tılsım Yedilisi', 'Küçük Arkana', 'Tılsım', 'Toprak', 7, 'İçe Dönük', 'Sağa', 'yedi tılsım, asma çalısı, çapa, bekleyen figür',
 'Uzun vadeli emeğin sabırlı değerlendirmesi. Tohumlar tuttu ve büyüyor; aceleyle sökmek yerine sabırla olgunlaşmasını beklemek kazandırır.',
 'Sabırsızlık, emeğin karşılığını sorgulama veya verimsiz bir yönteme zaman harcama. Stratejini küçük bir ayarla daha verimli hâle getir.'),
(71, 'Tılsım Sekizlisi', 'Küçük Arkana', 'Tılsım', 'Toprak', 8, 'İçe Dönük', 'Sağa', 'sekiz tılsım, çalışma tezgâhı, çekiç, kasaba',
 'Disiplinli pratik, beceri geliştirme ve sabırlı odaklanma. Düzenli ve özenli tekrarın seni gerçek ustalığa taşıdığı verimli bir çalışma dönemi.',
 'Mükemmeliyetçilik yüzünden tıkanma, tekdüzelikten sıkılma veya özensiz acele. Yaptığın işin anlamını hatırlayıp küçük hedefler koy.'),
(72, 'Tılsım Dokuzlusu', 'Küçük Arkana', 'Tılsım', 'Toprak', 9, 'Dengeli', 'Sola', 'dokuz tılsım, şahin, üzüm bağı, zarif bahçe',
 'Kendi emeğiyle kazanılmış bağımsızlık, öz yeterlilik ve zarif konfor. Kimseye muhtaç olmadan kurduğun düzenin haklı gururunu yaşıyorsun.',
 'Aşırı iş odaklılık, kendi değerini sadece başarıyla ölçme veya finansal disiplini gevşetme. Emek kadar dinlenmeye de yer aç.'),
(73, 'Tılsım Onlusu', 'Küçük Arkana', 'Tılsım', 'Toprak', 10, 'Birleşme', 'Sağa', 'on tılsım, köpekler, kemerli kapı, kuşaklar',
 'Kalıcı istikrar, uzun vadeli güvence, köklü miras ve sağlam temeller. Bugün inşa ettiğin yapı gelecekte de seni destekleyecek güçte.',
 'Kısa vadeli aile/maddi pürüzler veya geleneksel beklentilerle kendi yolun arasında gerilim. Uzun vadeli planı sadeleştirip sağlamlaştır.'),
(74, 'Tılsım Prensi', 'Küçük Arkana', 'Tılsım', 'Toprak', 11, 'Dengeli', 'Sola', 'elde tek tılsım, yeşil tarla, dağlar',
 'Çalışkan bir öğrenme dönemi, yeni bir kurs/proje fırsatı ve somut hedefe odaklanma. Küçük ama sağlam adımlar büyük sonuçlar doğurur.',
 'Erteleme, odak dağınıklığı veya planı hayata geçirmekte zorlanma. Büyük hedefi bugün yapabileceğin tek bir somut göreve böl.'),
(75, 'Tılsım Şövalyesi', 'Küçük Arkana', 'Tılsım', 'Toprak', 12, 'Dengeli', 'Sağa', 'siyah at, sürülmüş tarla, elde tılsım',
 'Sabırlı, güvenilir, yöntemli ve istikrarlı ilerleyiş. Hızlı parlayıp sönmek yerine adım adım ilerleyerek kesin sonuca ulaşma gücü.',
 'Aşırı rutin, inatçı yavaşlık veya değişiklikten çekinme. Güvenilir düzenini bozmadan küçük bir yenilik nefes aldırır.'),
(76, 'Tılsım Kraliçesi', 'Küçük Arkana', 'Tılsım', 'Toprak', 13, 'Birleşme', 'Sağa', 'tavşan, gül kemeri, tılsım, yeşil bahçe',
 'Pratik bilgelik, sıcak üretkenlik, düzen ve besleyici güven ortamı. Hem ayakları yere basan hem de çevresine huzur veren bereketli bir duruş.',
 'Kendini ihmal edip başkalarının yükünü toplama veya ev/iş dengesinin şaşması. Kendi konfor ve dinlenme alanını önceliklendir.'),
(77, 'Tılsım Kralı', 'Küçük Arkana', 'Tılsım', 'Toprak', 14, 'Dengeli', 'Öne', 'boğa başlı taht, üzüm işlemeli kaftan, kale, tılsım',
 'Somut başarı, güvenilir liderlik, kaynak yönetimi ve kalıcı bolluk. Disiplinli çabaların meyve verdiği, sağlam ve saygın bir zirve noktası.',
 'Aşırı maddeci bakış, esnekliğini kaybetme veya risk almaktan tamamen kaçınma. Kurduğun güvenceyi paylaşım ve esneklikle zenginleştir.');


INSERT OR IGNORE INTO desteler (ad, tur, ters_kart_aktif, aciklama) VALUES
('Klasik Rider-Waite (Dijital)', 'Dijital', 1, 'Uygulamanın 78 kartlık standart dijital destesi.'),
('Kişisel Fiziksel Destem', 'Fiziksel', 1, 'Masada gerçek kartlarla yapılan açılımları kaydetmek için.');

INSERT OR IGNORE INTO acilim_sablonlari (ad, kart_sayisi, pozisyonlar) VALUES
('Tek Kart (Günün Mesajı)', 1, 'Günün Odak Enerjisi'),
('Üç Kart Zaman Akışı', 3, 'Geçmiş / Kök,Şimdi / Merkez,Yakın Gelecek / Sonuç'),
('Üç Kart Zihin-Kalp-Eylem', 3, 'Zihin ve Düşünce,Kalp ve Duygu,Eylem ve Tavsiye'),
('Beş Kart Derin Analiz', 5, 'Mevcut Durum,Gizli Etken / Bilinçaltı,Engel veya Gerilim,Tavsiye,Olası Sonuç');


INSERT OR IGNORE INTO astroloji_takvimi (olay_id, tarih, baslik, tur, burc, gezegen, aciklama) VALUES
(1, '2026-12-04', 'İkizler Dolunayı', 'Ay Fazı', 'İkizler', 'Ay', 'İletişim, kararlar ve zihinsel süreçlerde netleşme ve tamamlanma dönemi.'),
(2, '2026-12-15', 'Merkür Yay Burcunda İleri Hareket', 'Retrograd', 'Yay', 'Merkür', 'İletişim ve planlamada gecikmelerin çözülmeye başladığı berraklaşma günü.'),
(3, '2026-12-19', 'Yay Yeniayı', 'Ay Fazı', 'Yay', 'Ay', 'Yeni vizyonlar, eğitim, uzun vadeli hedefler ve taze niyetler için güçlü başlangıç.'),
(4, '2026-12-21', 'Kış Gündönümü - Güneş Oğlak Geçişi', 'Transit', 'Oğlak', 'Güneş', 'Disiplin, somut hedefler ve uzun vadeli yapı kurma enerjisinin öne çıkması.'),
(5, '2027-01-03', 'Yengeç Dolunayı', 'Ay Fazı', 'Yengeç', 'Ay', 'Duygusal hassasiyet, aile/ev temaları ve içsel güven ihtiyacında farkındalık.'),
(6, '2027-01-18', 'Oğlak Yeniayı', 'Ay Fazı', 'Oğlak', 'Ay', 'Kariyer, akademik planlar ve somut sorumluluklarda yeni sayfa açma zamanı.'),
(7, '2027-01-20', 'Güneş Kova Burcuna Geçiş', 'Transit', 'Kova', 'Güneş', 'Özgün fikirler, teknoloji, bağımsızlık ve gelecek vizyonu temalarının güçlenmesi.'),
(8, '2027-02-02', 'Aslan Dolunayı', 'Ay Fazı', 'Aslan', 'Ay', 'Yaratıcılık, görünürlük, kalp meseleleri ve özgüven alanında zirve enerjisi.'),
(9, '2027-02-17', 'Kova Halkalı Güneş Tutulması', 'Tutulma', 'Kova', 'Güneş', 'Bireysel yön, topluluklar ve uzun vadeli hedeflerde büyük dönüşüm eşiği.');


INSERT OR IGNORE INTO kozmik_ajanda (ajanda_id, tarih, ay_burcu, ay_fazi, gokyuzu_olayi, niyet, gunluk_not) VALUES
(1, '2026-12-01', 'Terazi', 'Son Dördün', 'İkizler Dolunayı yaklaşıyor', 'Dengeyi ve zihinsel netliği korumak', 'Ders ve proje planlarımı sadeleştirdim, içim daha rahat.'),
(2, '2026-12-05', 'İkizler', 'Dolunay', 'İkizler Dolunayı etkisi sürüyor', 'Yarım kalan kararları netleştirmek', 'Sabah erken kalkıp projeyi hızlandırdım, iletişim akışı çok yüksek.');

INSERT OR IGNORE INTO acilimlar (acilim_id, tarih, baslik, konu_etiketi, acilim_turu, deste_id, soru, genel_yorum, durum, ajanda_id) VALUES
(1, '2026-12-01', 'Aralık Başı Genel Bakış', 'Genel', 'Üç Kart Zaman Akışı', 1, 'Aralık ayı benim için nasıl bir akışta ilerleyecek?',
 'Âşıklar ile başlayan seçim enerjisi Ermiş ile içsel netliğe dönüyor; Kupa İkilisi ise ayın devamında uyumlu bir dengeye işaret ediyor.', 'Gerçekleşti', 1);

INSERT OR IGNORE INTO acilim_kartlari (id, acilim_id, kart_id, sira, pozisyon, ters_mi, kart_rolu) VALUES
(1, 1, 6, 1, 'Geçmiş / Kök', 0, 'Ana Kart'),
(2, 1, 9, 2, 'Şimdi / Merkez', 0, 'Ana Kart'),
(3, 1, 37, 3, 'Yakın Gelecek / Sonuç', 0, 'Ana Kart');


-- UYGULAMANIN KULLANDIGI TEMEL SQL SORGULARI (CRUD, LEFT JOIN, ORDER BY)

/*

-- 1. SELECT + ORDER BY: 78 tarot kartini kart numarasina gore listeleme (Kart Kutuphanesi)
SELECT kart_id, ad, arkana_turu, seri, element, sayi, duz_anlam, ters_anlam
FROM tarot_kartlari
ORDER BY kart_id ASC;

-- 2. SELECT + LEFT JOIN + ORDER BY: Gecmis acilimlari deste adiyla birlikte tarihe gore getirme
SELECT a.acilim_id, a.tarih, a.baslik, a.konu_etiketi, a.acilim_turu,
       a.soru, a.genel_yorum, a.durum, d.ad AS deste_adi
FROM acilimlar a
LEFT JOIN desteler d ON a.deste_id = d.deste_id
ORDER BY a.tarih DESC, a.acilim_id DESC;

-- 3. SELECT + LEFT JOIN + ORDER BY: Secili acilima ait kartlari sira numarasina gore cekme
SELECT ak.sira, ak.pozisyon, ak.ters_mi, ak.kart_rolu,
       k.kart_id, k.ad, k.arkana_turu, k.element, k.duz_anlam, k.ters_anlam
FROM acilim_kartlari ak
LEFT JOIN tarot_kartlari k ON ak.kart_id = k.kart_id
WHERE ak.acilim_id = ?
ORDER BY ak.sira ASC;

-- 4. INSERT INTO: Yeni tarot acilimi ve kozmik ajanda kaydi ekleme
INSERT INTO acilimlar (tarih, baslik, konu_etiketi, acilim_turu, deste_id, soru, genel_yorum, durum)
VALUES (?, ?, ?, ?, ?, ?, ?, ?);

INSERT INTO kozmik_ajanda (tarih, ay_burcu, ay_fazi, gokyuzu_olayi, niyet, gunluk_not)
VALUES (?, ?, ?, ?, ?, ?);

-- 5. UPDATE: Gecmis acilimin durumunu veya kozmik ajanda kaydini guncelleme
UPDATE acilimlar
SET durum = ?
WHERE acilim_id = ?;

UPDATE kozmik_ajanda
SET tarih = ?, ay_burcu = ?, ay_fazi = ?, gokyuzu_olayi = ?, niyet = ?, gunluk_not = ?
WHERE ajanda_id = ?;

-- 6. DELETE FROM: Secili acilim, ajanda kaydi veya ozel deste silme
DELETE FROM kozmik_ajanda
WHERE ajanda_id = ?;

DELETE FROM desteler
WHERE deste_id = ?;

