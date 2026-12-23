# OpenStudio — kişisel stüdyo

## Çalıştırma
Codespaces ortamını yeniden oluşturduğunda panel 8501 numaralı özel portta açılır. Mevcut ortamda:
```sh
git pull
python -m pip install 'streamlit>=1.40,<2'
python -m streamlit run studio_app.py --server.address 127.0.0.1 --server.port 8501
```
Portu public yapma. Depo public olduğu için ses kayıtları, API anahtarları ve üretim çıktıları kesinlikle commit edilmemelidir.

## Gerçek üretim için gereken bağlantılar
- OPENAI_API_KEY ve OPENSTUDIO_LLM_MODEL: altı planlama rolünü çalıştırır.
- ACESTEP_URL: güvenilir, çalışır ACE-Step 1.5 API sunucusunun adresi.
- ACESTEP_API_KEY: sunucu kimlik doğrulaması gerektiriyorsa.
- Demucs: ayrı Python ortamında kurup OPENSTUDIO_DEMUCS_PYTHON ile o ortamın Python yolunu belirt. Model dosyaları ve uyumlu donanım gerekir.

Anahtarları Codespaces secrets üzerinden tanımla; .env dosyasını Git'e ekleme. ChatGPT/Suno bağlantı yetkileri bağımsız sunucuya otomatik aktarılmaz. Bu repo ücretli sunucu açmaz, abonelik satın almaz.

## Üretim
Söz, beste planı, aranje ve vokal planı hazırlanır. İnceleme geçerse ACE-Step tek vokalli kayıt üretir; Demucs aynı kayıttan vokal ve altyapıyı ayırır. Her iki sürüm aynı altyapıdan WAV/MP3 olarak hazırlanır. Ayrıştırma kalıntıları olabilir. Kişisel vokal dönüşümü ve harici uzman araçlarının tümü henüz uçtan uca bağlı değildir.
Hazır, zaman uyumlu iki ses kanalıyla panelin miks modu, üretim API'leri olmadan da kullanılabilir.

## Test
```sh
python -m pytest tests/test_song_pair.py tests/test_producer.py tests/test_production.py -q
```
Testler sentetik ses ve taklit API cevapları kullanır; profesyonel ses kalitesi veya canlı sağlayıcı bağlantısı doğrulaması değildir.
