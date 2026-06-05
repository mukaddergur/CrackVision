
# CrackVision: AI-Driven Structural Health Monitoring

CrackVision, beton yüzeylerdeki hasarları dijitalleştirerek yapısal sağlık izleme sürecini otomatize eden gelişmiş bir görüntü işleme ve analiz platformudur. Geleneksel mühendislik metotlarını yapay zeka ile birleştirerek hızlı ve güvenilir beton sağlığı analizi sunar.

## Projenin Amacı

İnşaat sahalarında veya rutin yapı kontrollerinde beton üzerindeki çatlakların manuel olarak tespiti zaman alıcı ve hatalara açık bir süreçtir. CrackVision, yüklenen görsellerden çatlakların geometrik ve yapısal özelliklerini çıkararak bir **Risk Puanı** hesaplar ve teknik bir **Mühendislik Analiz Raporu** oluşturur.

## Teknik Mimari

### 1. Görüntü İşleme Pipeline'ı

#### Gürültü Giderme

Görüntüdeki çevresel parazitleri azaltmak amacıyla Gaussian Blur ve benzeri filtreleme teknikleri uygulanır.

#### Kenar Tespiti (Canny Edge Detection)

Çatlakların sınırlarını belirlemek için gradyan tabanlı Canny kenar algılama yöntemi kullanılır.

#### Yönelim Analizi (Hough Transform)

Çatlakların uzaysal yönelimleri ve açıları belirlenerek yapısal zayıflık göstergeleri analiz edilir.

### 2. Analiz ve Skorlama

Sistem, aşağıdaki temel metrikleri kullanarak 0-100 arasında normalize edilmiş bir risk puanı üretir:

* **Edge Density (Kenar Yoğunluğu)**
* **Crack Area Ratio (Çatlak Alan Oranı)**

#### Risk Seviyeleri

| Risk Puanı | Risk Düzeyi | Açıklama                                     |
| ---------- | ----------- | -------------------------------------------- |
| 0 - 20     | Düşük Risk  | Yapısal bütünlük korunmaktadır.              |
| 21 - 50    | Orta Risk   | Periyodik kontrol ve izleme önerilir.        |
| 51 - 100   | Yüksek Risk | Statik inceleme ve acil müdahale gereklidir. |

## Başlatma Rehberi

### Gereksinimler

* Python 3.12+
* streamlit
* opencv-python
* pandas
* fpdf
* numpy

### Kurulum

```bash
# Depoyu klonlayın
git clone https://github.com/kullaniciadi/CrackVision.git

# Proje dizinine geçin
cd CrackVision

# Sanal ortam oluşturun
python -m venv venv

# Sanal ortamı etkinleştirin
# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

# Bağımlılıkları yükleyin
pip install -r requirements.txt

# Uygulamayı başlatın
streamlit run app.py
```

## Örnek İş Akışı

### Veri Girişi

Analiz edilecek beton yüzey görüntüsü sisteme yüklenir.

### Görüntü İşleme

OpenCV tabanlı algoritmalar kullanılarak çatlaklar tespit edilir, maskelenir ve ilgili öznitelikler çıkarılır.

### Risk Analizi

Elde edilen metrikler doğrultusunda yapay zeka destekli skorlama motoru tarafından risk seviyesi hesaplanır.

### Raporlama

Tek tıklamayla teknik bulguları ve analiz sonuçlarını içeren PDF formatında mühendislik raporu oluşturulur.

## Neden CrackVision?

### Hız

Saniyeler içerisinde teknik analiz ve raporlama sağlar.

### Doğruluk

Mühendislik parametreleri ile desteklenmiş objektif risk değerlendirmesi sunar.

### Taşınabilirlik

Web tabanlı yapısı sayesinde mobil cihazlar üzerinden sahada kullanım imkânı sağlar.

## Sonuç

CrackVision, görüntü işleme ve yapay zeka teknolojilerini bir araya getirerek beton yüzeylerdeki çatlakların hızlı, güvenilir ve standartlaştırılmış şekilde analiz edilmesini sağlar. Proje, yapısal sağlık izleme teknolojilerini daha erişilebilir hale getirmeyi ve mühendislik süreçlerinde verimliliği artırmayı amaçlamaktadır.
