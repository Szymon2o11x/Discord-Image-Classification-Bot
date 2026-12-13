# Discord-Image-Classification-Bot
You send a image with command $detect and it'll try to detect what class it is but theres only  the segregations classes and it's local hosted

# ♻️ EcoVision AI – Inteligentny bot do segregacji odpadów

## 📌 Opis projektu

EcoVision AI to bot Discord wykorzystujący sztuczną inteligencję do rozpoznawania odpadów na podstawie przesłanych zdjęć.

Bot analizuje obraz za pomocą modelu wytrenowanego w **Teachable Machine**, rozpoznaje rodzaj odpadu i podpowiada, do którego pojemnika należy go wyrzucić.

Projekt ma na celu ułatwienie prawidłowej segregacji śmieci oraz zwiększenie świadomości ekologicznej.

## ✨ Funkcje

- 📷 Rozpoznawanie odpadów na podstawie zdjęć przesłanych na Discordzie.
- 🤖 Wykorzystanie modelu sztucznej inteligencji.
- 📊 Wyświetlanie wyniku rozpoznawania i poziomu pewności w procentach.
- 🔍 Próg pewności rozpoznania wynoszący 80%.
- ⚠️ Informowanie o nierozpoznanej klasie lub możliwej złej jakości zdjęcia.
- ♻️ Wyświetlanie porad dotyczących prawidłowej segregacji.
- 💡 Ciekawostki ekologiczne dotyczące poszczególnych rodzajów odpadów.
- 💻 Wyświetlanie wyników analizy również w terminalu.

## 🗑️ Rozpoznawane klasy odpadów

Bot rozpoznaje 6 kategorii:

| Klasa | Rodzaj odpadu | Pojemnik |
|---|---|---|
| BIO | Odpady organiczne | Brązowy |
| METAL | Metalowe odpady | Żółty |
| PAPER | Papier i tektura | Niebieski |
| PLASTIC | Tworzywa sztuczne | Żółty |
| GLASS | Szkło opakowaniowe | Zielony |
| CARTON | Kartony po napojach | Żółty |

## 🛠️ Wykorzystane technologie

- **Python** – główny język programowania.
- **Discord.py** – obsługa bota Discord.
- **Teachable Machine** – trenowanie modelu rozpoznawania odpadów.
- **TensorFlow / Keras** – uruchamianie modelu sztucznej inteligencji.
- **Pillow (PIL)** – przetwarzanie przesłanych zdjęć.
- **NumPy** – przygotowywanie danych obrazu do analizy.

## 📂 Struktura projektu

```text
EcoVision-AI/
│
├── main.py          # Główny kod bota Discord
├── model.py         # Funkcja rozpoznawania odpadów
├── keras_model.h5   # Wytrenowany model AI
├── labels.txt       # Nazwy rozpoznawanych klas
└── README.md        # Dokumentacja projektu
```

## ⚙️ Instalacja

1. Zainstaluj Python.
2. Pobierz projekt.
3. Zainstaluj wymagane biblioteki:

```bash
pip install discord.py
pip install tensorflow
pip install tf-keras
pip install pillow
pip install numpy
```

4. Umieść pliki `keras_model.h5` oraz `labels.txt` w folderze projektu.
5. Wstaw token swojego bota Discord w pliku `main.py`.
6. Uruchom program:

```bash
python main.py
```

## 🚀 Jak korzystać z bota?

1. Uruchom bota na Discordzie.
2. Prześlij zdjęcie odpadu na kanał, na którym bot ma dostęp.
3. Wpisz komendę:

```text
$detect
```

4. Bot przeanalizuje przesłane zdjęcie.
5. Jeśli pewność rozpoznania wynosi co najmniej 80%, wyświetli rozpoznaną klasę, procent pewności oraz poradnik segregacji.
6. Jeśli pewność jest niższa niż 80%, bot poinformuje o nierozpoznaniu klasy lub możliwej złej jakości zdjęcia.

## 📊 Próg pewności rozpoznania

Projekt wykorzystuje próg pewności wynoszący **80%**.

- 80% lub więcej – wynik zostaje zaakceptowany.
- Poniżej 80% – bot odrzuca wynik i informuje o problemie.

Wynik oraz wykryta klasa są dodatkowo wyświetlane w terminalu.

## 🎯 Cel projektu

Celem EcoVision AI jest połączenie sztucznej inteligencji z edukacją ekologiczną. Projekt pomaga użytkownikom nauczyć się prawidłowego segregowania odpadów i pokazuje, jak AI może wspierać codzienne działania na rzecz ochrony środowiska.

---

**EcoVision AI – Segreguj mądrze z pomocą sztucznej inteligencji! ♻️**
