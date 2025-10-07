#DemoQA Practice Form Tests

## 1-Açılış testi
* Go to google

## 2-Form sayfası başarıyla açılmalı
* Form sayfası açılır
* Form sayfası kontrol edilir

## 3-İsim başarıyla girilmeli
* Form sayfası açılır
* "firstName" alanına "Beyza" verisi girilir
* Girilen isim kontrol edilir

## 4-Soyisim başarıyla girilir
* Form sayfası açılır
* "lastName" alanına "Uslu" verisi girilir
* Girilen soyisim kontrol edilir

## 5-First Name alanına rakam girilmemeli
* Form sayfası açılır
* "firstName" alanına "12345" verisi girilir

## 6-First Name alanına karakter girilmemeli
* Form sayfası açılır
* "firstName" alanına "Beyza!" verisi girilir

## 7-Last Name alanına rakam veya karakter girilmemeli
* Form sayfası açılır
* "lastName" alanına "54321" verisi girilir
* Form sayfası açılır

## 8-Last Name alanına karakter girilmemeli
* Form sayfası açılır
* "lastName" alanına "Uslu@" verisi girilir

## 9-First Name boş bırakıldığında form submit edilememeli
* Form sayfası açılır
* "lastName" alanına "Uslu" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5555555555" verisi girilir
* "submit" butonuna tıklanır
* "firstName" alanı hata vermeli
* Form gönderilmemelidir

## 10-Last Name boş bırakıldığında form submit edilememeli
* Form sayfası açılır
* "firstName" alanına "Yiğit" verisi girilir
* Gender alanı "Male" seçilir
* "userNumber" alanına "5555555555" verisi girilir
* "submit" butonuna tıklanır
* "lastName" alanı hata vermeli
* Form gönderilmemelidir

## 11-Email başarıyla girilmeli
* Form sayfası açılır
* "userEmail" alanına "test@mail.com" verisi girilir
* Girilen email kontrol edilir

## 12-Geçersiz email girildiğinde hata vermeli
* Form sayfası açılır
* "firstName" alanına "Beyza" verisi girilir
* "lastName" alanına "Uslu" verisi girilir
* "userNumber" alanına "5414335669" verisi girilir
* "userEmail" alanına "testmail.com" verisi girilir
* "submit" butonuna tıklanır
* "userEmail" alanı hata vermeli
* Form gönderilmemelidir

## 13-.com olmadan girilen email hata vermeli
* Form sayfası açılır
* "userEmail" alanına "test@mail" verisi girilir
* "submit" butonuna tıklanır
* "userEmail" alanı hata vermeli

## 14-Mobile number alanına harf veya karakter girildiğinde kabul edilmemeli
* Form sayfası açılır
* "userNumber" alanına "abc!@#123" verisi girilir
* "userNumber" alanında sadece rakam kalmalı

## 15-Geçersiz numara girildiğinde hata vermeli
* Form sayfası açılır
* "firstName" alanına "Beyza" verisi girilir
* "lastName" alanına "Uslu" verisi girilir
* "userNumber" alanına "abc!@#123" verisi girilir
* "submit" butonuna tıklanır
* "userNumber" alanı hata vermeli


## Subjects alanına geçersiz değer girildiğinde kaydedilmemeli
* Form sayfası açılır
* "firstName" alanına "Merve" verisi girilir
* "lastName" alanına "Gül" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5414335669" verisi girilir
* "subjectsInput" alanına "DenemeDersi" verisi girilir
* "submit" butonuna tıklanır


## 16-Birden fazla ders seçilebilmeli
* Form sayfası açılır
* "subjectsInput" alanına "Arts" verisi girilir


## 17-Birden fazla ders seçilebilmeli
* Form sayfası açılır
* "subjectsInput" alanına "Biology" verisi girilir
* "subjectsInput" alanına "Maths" verisi girilir


## 18-Gender seçilmediğinde form submit edilememeli
* Form sayfası açılır
* "firstName" alanına "Ali" verisi girilir
* "lastName" alanına "Veli" verisi girilir
* "userNumber" alanına "5555555555" verisi girilir
* "submit" butonuna tıklanır
* Form gönderilmemelidir

## 19-Sport hobisi seçildiğinde form kaydedilebilmeli
* Form sayfası açılır
* "firstName" alanına "Ali" verisi girilir
* "lastName" alanına "Yılmaz" verisi girilir
* Gender alanı "Male" seçilir
* "userNumber" alanına "5555555555" verisi girilir
* hobbies alanına "Sports" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 20-Reading hobisi seçildiğinde form kaydedilebilmeli
* Form sayfası açılır
* "firstName" alanına "Ayşe" verisi girilir
* "lastName" alanına "Kaya" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5554443322" verisi girilir
* hobbies alanına "Reading" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 21-Music hobisi seçildiğinde form kaydedilebilmeli
* Form sayfası açılır
* "firstName" alanına "Mehmet" verisi girilir
* "lastName" alanına "Demir" verisi girilir
* Gender alanı "Male" seçilir
* "userNumber" alanına "5551234567" verisi girilir
* hobbies alanına "Music" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 22- Doğum tarihi bugünden sonraki bir tarih olmamalı - bug
* Form sayfası açılır
* "firstName" alanına "Ayşe" verisi girilir
* "lastName" alanına "Kaya" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5554443322" verisi girilir
* date alanına "01/01/2026" verisi girilir
* "date" alanı hata vermeli
* "submit" butonuna tıklanır
* Form gönderilmemelidir

## 23-Current Address alanı doldurulmalı
* Form sayfası açılır
* "firstName" alanına "Elif" verisi girilir
* "lastName" alanına "Kaya" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5312345678" verisi girilir
* "currentAddress" alanına "Ankara Çankaya 123. Sokak No:45" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 24-Resim alanına dosya yüklenmesi
* Form sayfası açılır
* "firstName" alanına "Merve" verisi girilir
* "lastName" alanına "Gül" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5414335669" verisi girilir
* "submit" butonuna tıklanır
* "uploadPicture" alanına "C:\\Users\\beyza\\OneDrive\\Masaüstü\\metin.txt" dosyası yüklenir
* Yüklenen dosya adı formda görünmelidir


## 25-State olarak NCR seçilir
* Form sayfası açılır
* state alanına "NCR" verisi girilir

## 26-State olarak Uttar Pradesh seçilir
* Form sayfası açılır
* state alanına "Uttar Pradesh" verisi girilir

## 27-State olarak Haryana seçilir
* Form sayfası açılır
* state alanına "Haryana" verisi girilir

## 28-State olarak Rajastan seçilir
* Form sayfası açılır
* state alanına "Rajastan" verisi girilir

## 29-State seçildiğinde City seçilmeden form kaydedilmemeli
* Form sayfası açılır
* state alanına "NCR" verisi girilir
* "firstName" alanına "Mehmet" verisi girilir
* "lastName" alanına "Demir" verisi girilir
* Gender alanı "Male" seçilir
* "userNumber" alanına "5551234567" verisi girilir
* "submit" butonuna tıklanır
* Formda state bilgisi görünmemelidir


## 30-NCR seçildiğinde City olarak "Gurgaon" seçilebilmeli
* Form sayfası açılır
* state alanına "NCR" verisi girilir
* City alanına "Gurgaon" verisi girilir
* "firstName" alanına "Mehmet" verisi girilir
* "lastName" alanına "Demir" verisi girilir
* Gender alanı "Male" seçilir
* "userNumber" alanına "5551234567" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli


## 31-Uttar Pradesh seçildiğinde City olarak "Agra" seçilebilmeli
* Form sayfası açılır
* state alanına "Uttar Pradesh" verisi girilir
* City alanına "Agra" verisi girilir
* "firstName" alanına "Beyza" verisi girilir
* "lastName" alanına "Uslu" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5419996872" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 32-Uttar Pradesh seçildiğinde City olarak "Lucknow" seçilebilmeli
* Form sayfası açılır
* state alanına "Uttar Pradesh" verisi girilir
* City alanına "Lucknow" verisi girilir
* "firstName" alanına "Sema" verisi girilir
* "lastName" alanına "Sevim" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5484864865" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 33-Haryana seçildiğinde City olarak "Karnal" seçilebilmeli
* Form sayfası açılır
* state alanına "Haryana" verisi girilir
* City alanına "Karnal" verisi girilir
* "firstName" alanına "İrem" verisi girilir
* "lastName" alanına "Yarar" verisi girilir
* Gender alanı "Female" seçilir
* "userNumber" alanına "5484864765" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli

## 34-Kullanıcı formu başarılı şekilde doldurur ve gönderir / e2e
* Form sayfası açılır
* state alanına "NCR" verisi girilir
* City alanına "Delhi" verisi girilir
* "uploadPicture" alanına "C:\\Users\\beyza\\OneDrive\\Masaüstü\\metin.txt" dosyası yüklenir
* "subjectsInput" alanına "Maths" verisi girilir
* "firstName" alanına "Mehmet" verisi girilir
* "lastName" alanına "Demir" verisi girilir
* Gender alanı "Male" seçilir
* "userNumber" alanına "5551234567" verisi girilir
* hobbies alanına "Reading" verisi girilir
* "currentAddress" alanına "Ankara Çankaya 123. Sokak No:45" verisi girilir
* "date" alanına "01/01/1990" verisi girilir
* "userEmail" alanına "test@mail.com" verisi girilir
* "submit" butonuna tıklanır
* Form başarıyla kaydedilmeli
