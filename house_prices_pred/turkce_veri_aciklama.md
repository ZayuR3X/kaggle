# Veri Açıklaması - Türkçe

**MSSubClass**: Satışa konu olan konut türünü tanımlar.

        20	1-KATLI 1946 VE SONRASI TÜM STILLER
        30	1-KATLI 1945 VE ÖNCESİ
        40	1-KATLI ÇATI KATI BİTMİŞ TÜM YAŞLAR
        45	1-1/2 KATLI - BİTMEMİŞ TÜM YAŞLAR
        50	1-1/2 KATLI BİTMİŞ TÜM YAŞLAR
        60	2-KATLI 1946 VE SONRASI
        70	2-KATLI 1945 VE ÖNCESİ
        75	2-1/2 KATLI TÜM YAŞLAR
        80	SPLIT VEYA ÇOK SEVİYELİ
        85	SPLIT FOYER
        90	DUBLEKSs - TÜM STİL VE YAŞLAR
       120	1-KATLI PUD (Planlı Ünite Geliştirme) - 1946 VE SONRASI
       150	1-1/2 KATLI PUD - TÜM YAŞLAR
       160	2-KATLI PUD - 1946 VE SONRASI
       180	PUD - ÇOK SEVİYELİ - SPLIT SEVİYE/FOYER DAHİL
       190	2 AİLELİK DÖNÜŞÜM - TÜM STİL VE YAŞLAR

**MSZoning**: Satışın genel imar sınıflandırmasını tanımlar.
		
       A	Tarım
       C	Ticari
       FV	Yüzen Köy Konut
       I	Sanayi
       RH	Yüksek Yoğunluklu Konut
       RL	Düşük Yoğunluklu Konut
       RP	Düşük Yoğunluklu Park Konut
       RM	Orta Yoğunluklu Konut
	
**LotFrontage**: Mülke bağlı sokağın doğrusal fit cinsinden uzunluğu

**LotArea**: Arsa büyüklüğü metrekare cinsinden

**Street**: Mülke yol erişim türü

       Grvl	Çakıl
       Pave	Asfalt
       	
**Alley**: Mülke geçit erişim türü

       Grvl	Çakıl
       Pave	Asfalt
       NA 	Geçit erişimi yok
		
**LotShape**: Mülkün genel şekli

       Reg	Düzenli
       IR1	Hafif düzensiz
       IR2	Orta derecede düzensiz
       IR3	Düzensiz
       
**LandContour**: Mülkün düzlüğü

       Lvl	Neredeyse düz/seviye
       Bnk	Eğimli - Sokak seviyesinden binaya hızlı ve belirgin yükselme
       HLS	Yamaç - Yan yana belirgin eğim
       Low	Çukur
		
**Utilities**: Mevcut altyapı türü
		
       AllPub	Tüm kamu altyapıları (E,G,W,& S)
       NoSewr	Elektrik, Gaz ve Su (Fosseptik)
       NoSeWa	Sadece Elektrik ve Gaz
       ELO	Sadece elektrik
	
**LotConfig**: Arsa konfigürasyonu

       Inside	İç arsa
       Corner	Köşe arsa
       CulDSac	Çıkmaz sokak
       FR2	Mülkün 2 tarafında cephe
       FR3	Mülkün 3 tarafında cephe
	
**LandSlope**: Mülkün eğimi
		
       Gtl	Hafif eğim
       Mod	Orta eğim
       Sev	Şiddetli eğim
	
**Neighborhood**: Ames şehir sınırları içindeki fiziksel konumlar

       Blmngtn	Bloomington Heights
       Blueste	Bluestem
       BrDale	Briardale
       BrkSide	Brookside
       ClearCr	Clear Creek
       CollgCr	College Creek
       Crawfor	Crawford
       Edwards	Edwards
       Gilbert	Gilbert
       IDOTRR	Iowa DOT ve Demiryolu
       MeadowV	Meadow Village
       Mitchel	Mitchell
       Names	North Ames
       NoRidge	Northridge
       NPkVill	Northpark Villa
       NridgHt	Northridge Heights
       NWAmes	Northwest Ames
       OldTown	Old Town
       SWISU	Iowa Eyalet Üniversitesi Güney ve Batısı
       Sawyer	Sawyer
       SawyerW	Sawyer West
       Somerst	Somerset
       StoneBr	Stone Brook
       Timber	Timberland
       Veenker	Veenker
			
**Condition1**: Çeşitli koşullara yakınlık
	
       Artery	Ana caddeye bitişik
       Feedr	Besleyici sokağa bitişik
       Norm	Normal
       RRNn	Kuzey-Güney Demiryoluna 200' mesafede
       RRAn	Kuzey-Güney Demiryoluna bitişik
       PosN	Pozitif saha dışı özelliğe yakın--park, yeşil alan, vb.
       PosA	Pozitif saha dışı özelliğe bitişik
       RRNe	Doğu-Batı Demiryoluna 200' mesafede
       RRAe	Doğu-Batı Demiryoluna bitişik
	
**Condition2**: Çeşitli koşullara yakınlık (birden fazla mevcut ise)
		
       Artery	Ana caddeye bitişik
       Feedr	Besleyici sokağa bitişik
       Norm	Normal
       RRNn	Kuzey-Güney Demiryoluna 200' mesafede
       RRAn	Kuzey-Güney Demiryoluna bitişik
       PosN	Pozitif saha dışı özelliğe yakın--park, yeşil alan, vb.
       PosA	Pozitif saha dışı özelliğe bitişik
       RRNe	Doğu-Batı Demiryoluna 200' mesafede
       RRAe	Doğu-Batı Demiryoluna bitişik
	
**BldgType**: Konut türü
		
       1Fam	Tek ailelik müstakil
       2FmCon	İki ailelik dönüşüm; aslen tek ailelik konut olarak inşa edilmiş
       Duplx	Dubleks
       TwnhsE	Sıra ev uç ünite
       TwnhsI	Sıra ev iç ünite
	
**HouseStyle**: Konut stili
	
       1Story	Tek katlı
       1.5Fin	Bir buçuk katlı: 2. seviye bitmiş
       1.5Unf	Bir buçuk katlı: 2. seviye bitmemiş
       2Story	İki katlı
       2.5Fin	İki buçuk katlı: 2. seviye bitmiş
       2.5Unf	İki buçuk katlı: 2. seviye bitmemiş
       SFoyer	Split Foyer
       SLvl	Split Level
	
**OverallQual**: Evin genel malzeme ve bitirme kalitesini değerlendirir

       10	Çok Mükemmel
       9	Mükemmel
       8	Çok İyi
       7	İyi
       6	Ortalamanın Üstünde
       5	Ortalama
       4	Ortalamanın Altında
       3	Vasat
       2	Kötü
       1	Çok Kötü
	
**OverallCond**: Evin genel durumunu değerlendirir

       10	Çok Mükemmel
       9	Mükemmel
       8	Çok İyi
       7	İyi
       6	Ortalamanın Üstünde
       5	Ortalama
       4	Ortalamanın Altında
       3	Vasat
       2	Kötü
       1	Çok Kötü
		
**YearBuilt**: Orijinal inşaat tarihi

**YearRemodAdd**: Yenileme tarihi (yenileme veya ekleme yoksa inşaat tarihiyle aynı)

**RoofStyle**: Çatı türü

       Flat	Düz
       Gable	Beşik çatı
       Gambrel	Gambrel (Ahır)
       Hip	Kırma çatı
       Mansard	Mansard
       Shed	Tek eğimli
		
**RoofMatl**: Çatı malzemesi

       ClyTile	Kiremit
       CompShg	Standart (Kompozit) Kiremit
       Membran	Membran
       Metal	Metal
       Roll	Rulo
       Tar&Grv	Çakıl ve Katran
       WdShake	Ahşap Shingle
       WdShngl	Ahşap Kiremit
		
**Exterior1st**: Evdeki dış kaplama

       AsbShng	Asbest Kiremit
       AsphShn	Asfalt Kiremit
       BrkComm	Ortak Tuğla
       BrkFace	Tuğla Kaplama
       CBlock	Cüruf Blok
       CemntBd	Çimento Levha
       HdBoard	Sert Levha
       ImStucc	Taklit Sıva
       MetalSd	Metal Kaplama
       Other	Diğer
       Plywood	Kontrplak
       PreCast	Prefabrik
       Stone	Taş
       Stucco	Sıva
       VinylSd	Vinil Kaplama
       Wd Sdng	Ahşap Kaplama
       WdShing	Ahşap Kiremit
	
**Exterior2nd**: Evdeki dış kaplama (birden fazla malzeme varsa)

       AsbShng	Asbest Kiremit
       AsphShn	Asfalt Kiremit
       BrkComm	Ortak Tuğla
       BrkFace	Tuğla Kaplama
       CBlock	Cüruf Blok
       CemntBd	Çimento Levha
       HdBoard	Sert Levha
       ImStucc	Taklit Sıva
       MetalSd	Metal Kaplama
       Other	Diğer
       Plywood	Kontrplak
       PreCast	Prefabrik
       Stone	Taş
       Stucco	Sıva
       VinylSd	Vinil Kaplama
       Wd Sdng	Ahşap Kaplama
       WdShing	Ahşap Kiremit
	
**MasVnrType**: Kagir kaplama türü

       BrkCmn	Ortak Tuğla
       BrkFace	Tuğla Kaplama
       CBlock	Cüruf Blok
       None	Yok
       Stone	Taş
	
**MasVnrArea**: Kagir kaplama alanı metrekare cinsinden

**ExterQual**: Dış yüzeydeki malzeme kalitesini değerlendirir
		
       Ex	Mükemmel
       Gd	İyi
       TA	Ortalama/Tipik
       Fa	Vasat
       Po	Kötü
		
**ExterCond**: Dış yüzeydeki malzemenin mevcut durumunu değerlendirir
		
       Ex	Mükemmel
       Gd	İyi
       TA	Ortalama/Tipik
       Fa	Vasat
       Po	Kötü
		
**Foundation**: Temel türü
		
       BrkTil	Tuğla ve Kiremit
       CBlock	Cüruf Blok
       PConc	Dökme Beton
       Slab	Radye
       Stone	Taş
       Wood	Ahşap
		
**BsmtQual**: Bodrum yüksekliğini değerlendirir

       Ex	Mükemmel (100+ inç)
       Gd	İyi (90-99 inç)
       TA	Tipik (80-89 inç)
       Fa	Vasat (70-79 inç)
       Po	Kötü (<70 inç)
       NA	Bodrum Yok
		
**BsmtCond**: Bodrumun genel durumunu değerlendirir

       Ex	Mükemmel
       Gd	İyi
       TA	Tipik - hafif nem kabul edilir
       Fa	Vasat - nem veya çatlama veya oturma
       Po	Kötü - Şiddetli çatlama, oturma veya ıslaklık
       NA	Bodrum Yok
	
**BsmtExposure**: Yürüyüş çıkışı veya bahçe seviyesi duvarlarını ifade eder

       Gd	İyi Maruz Kalma
       Av	Ortalama Maruz Kalma (split seviyeler veya foyer'ler tipik olarak ortalama veya üstü puan alır)
       Mn	Minimum Maruz Kalma
       No	Maruz Kalma Yok
       NA	Bodrum Yok
	
**BsmtFinType1**: Bodrum bitmiş alan değerlendirmesi

       GLQ	İyi Yaşam Alanları
       ALQ	Ortalama Yaşam Alanları
       BLQ	Ortalamanın Altında Yaşam Alanları
       Rec	Ortalama Dinlence Odası
       LwQ	Düşük Kalite
       Unf	Bitmemiş
       NA	Bodrum Yok
		
**BsmtFinSF1**: Tip 1 bitmiş metrekare

**BsmtFinType2**: Bodrum bitmiş alan değerlendirmesi (çoklu tipler varsa)

       GLQ	İyi Yaşam Alanları
       ALQ	Ortalama Yaşam Alanları
       BLQ	Ortalamanın Altında Yaşam Alanları
       Rec	Ortalama Dinlence Odası
       LwQ	Düşük Kalite
       Unf	Bitmemiş
       NA	Bodrum Yok

**BsmtFinSF2**: Tip 2 bitmiş metrekare

**BsmtUnfSF**: Bodrum alanının bitmemiş metrekaresi

**TotalBsmtSF**: Toplam bodrum alanı metrekaresi

**Heating**: Isıtma türü
		
       Floor	Taban Sobası
       GasA	Gaz zorlamalı sıcak hava sobası
       GasW	Gaz sıcak su veya buhar ısıtma
       Grav	Yerçekimi sobası
       OthW	Gaz dışında sıcak su veya buhar ısıtma
       Wall	Duvar sobası
		
**HeatingQC**: Isıtma kalitesi ve durumu

       Ex	Mükemmel
       Gd	İyi
       TA	Ortalama/Tipik
       Fa	Vasat
       Po	Kötü
		
**CentralAir**: Merkezi klima

       N	Hayır
       Y	Evet
		
**Electrical**: Elektrik sistemi

       SBrkr	Standart Devre Kesiciler ve Romex
       FuseA	60 AMP üstü Sigorta Kutusu ve tüm Romex kablolama (Ortalama)
       FuseF	60 AMP Sigorta Kutusu ve çoğunlukla Romex kablolama (Vasat)
       FuseP	60 AMP Sigorta Kutusu ve çoğunlukla düğme ve tüp kablolama (kötü)
       Mix	Karışık
		
**1stFlrSF**: Birinci kat metrekaresi
 
**2ndFlrSF**: İkinci kat metrekaresi

**LowQualFinSF**: Düşük kalite bitmiş metrekare (tüm katlar)

**GrLivArea**: Zemin üstü yaşam alanı metrekaresi

**BsmtFullBath**: Bodrum tam banyoları

**BsmtHalfBath**: Bodrum yarım banyoları

**FullBath**: Zemin üstü tam banyolar

**HalfBath**: Zemin üstü yarım banyolar

**BedroomAbvGr**: Zemin üstü yatak odaları (bodrum yatak odaları dahil DEĞİL)

**KitchenAbvGr**: Zemin üstü mutfaklar

**KitchenQual**: Mutfak kalitesi

       Ex	Mükemmel
       Gd	İyi
       TA	Tipik/Ortalama
       Fa	Vasat
       Po	Kötü
       	
**TotRmsAbvGrd**: Zemin üstü toplam odalar (banyolar dahil değil)

**Functional**: Ev işlevselliği (kesintiler gerekçelendirilmediği sürece tipik varsayılır)

       Typ	Tipik İşlevsellik
       Min1	Küçük Kesintiler 1
       Min2	Küçük Kesintiler 2
       Mod	Orta Kesintiler
       Maj1	Büyük Kesintiler 1
       Maj2	Büyük Kesintiler 2
       Sev	Ciddi Hasar
       Sal	Sadece Kurtarma
		
**Fireplaces**: Şömine sayısı

**FireplaceQu**: Şömine kalitesi

       Ex	Mükemmel - İstisnaî Kagir Şömine
       Gd	İyi - Ana seviyede Kagir Şömine
       TA	Ortalama - Ana yaşam alanında Prefabrik Şömine veya bodrumda Kagir Şömine
       Fa	Vasat - Bodrumda Prefabrik Şömine
       Po	Kötü - Ben Franklin Sobası
       NA	Şömine Yok
		
**GarageType**: Garaj konumu
		
       2Types	Birden fazla garaj türü
       Attchd	Eve bitişik
       Basment	Bodrum Garajı
       BuiltIn	Dahili (Garaj evin parçası - tipik olarak garaj üstünde oda var)
       CarPort	Araç Barınağı
       Detchd	Evden ayrı
       NA	Garaj Yok
		
**GarageYrBlt**: Garajın inşa edildiği yıl
		
**GarageFinish**: Garajın iç bitirimi

       Fin	Bitmiş
       RFn	Kaba Bitmiş
       Unf	Bitmemiş
       NA	Garaj Yok
		
**GarageCars**: Garaj büyüklüğü araç kapasitesi cinsinden

**GarageArea**: Garaj büyüklüğü metrekare cinsinden

**GarageQual**: Garaj kalitesi

       Ex	Mükemmel
       Gd	İyi
       TA	Tipik/Ortalama
       Fa	Vasat
       Po	Kötü
       NA	Garaj Yok
		
**GarageCond**: Garaj durumu

       Ex	Mükemmel
       Gd	İyi
       TA	Tipik/Ortalama
       Fa	Vasat
       Po	Kötü
       NA	Garaj Yok
		
**PavedDrive**: Asfalt araba yolu

       Y	Asfalt
       P	Kısmi Asfalt
       N	Toprak/Çakıl
		
**WoodDeckSF**: Ahşap teras alanı metrekare cinsinden

**OpenPorchSF**: Açık veranda alanı metrekare cinsinden

**EnclosedPorch**: Kapalı veranda alanı metrekare cinsinden

**3SsnPorch**: Üç mevsim veranda alanı metrekare cinsinden

**ScreenPorch**: Telli veranda alanı metrekare cinsinden

**PoolArea**: Havuz alanı metrekare cinsinden

**PoolQC**: Havuz kalitesi
		
       Ex	Mükemmel
       Gd	İyi
       TA	Ortalama/Tipik
       Fa	Vasat
       NA	Havuz Yok
		
**Fence**: Çit kalitesi
		
       GdPrv	İyi Mahremiyet
       MnPrv	Minimum Mahremiyet
       GdWo	İyi Ahşap
       MnWw	Minimum Ahşap/Tel
       NA	Çit Yok
	
**MiscFeature**: Diğer kategorilerde kapsamayan çeşitli özellik
		
       Elev	Asansör
       Gar2	2. Garaj (garaj bölümünde tanımlanmamışsa)
       Othr	Diğer
       Shed	Barınak (100 SF üstü)
       TenC	Tenis Kortu
       NA	Yok
		
**MiscVal**: Çeşitli özelliğin $ değeri

**MoSold**: Satış Ayı (AA)

**YrSold**: Satış Yılı (YYYY)

**SaleType**: Satış türü
		
       WD 	Garanti Belgesi - Geleneksel
       CWD	Garanti Belgesi - Nakit
       VWD	Garanti Belgesi - VA Kredisi
       New	Yeni inşa edilmiş ve satılmış ev
       COD	Mahkeme Memuru Belgesi/Miras
       Con	Sözleşme %15 Peşin ödeme normal şartlar
       ConLw	Sözleşme Düşük peşin ödeme ve düşük faiz
       ConLI	Sözleşme Düşük Faiz
       ConLD	Sözleşme Düşük Peşin
       Oth	Diğer
		
**SaleCondition**: Satış koşulu

       Normal	Normal Satış
       Abnorml	Anormal Satış - takas, haciz, kısa satış
       AdjLand	Bitişik Arazi Satın Alma
       Alloca	Tahsis - ayrı tapularla iki bağlantılı mülk, tipik olarak garaj üniteli daire
       Family	Aile üyeleri arası satış
       Partial	Ev son değerlendirildiğinde tamamlanmamış (Yeni Evlerle ilişkili)