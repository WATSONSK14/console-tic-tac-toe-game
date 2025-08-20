# 🎮 Tic Tac Toe (XOX) Oyunu

Bu proje, Python kullanılarak geliştirilmiş basit bir Tic Tac Toe (XOX) oyunudur. Oyun, kullanıcı ile bilgisayar arasında oynanır.

## 🚀 Özellikler

- **İnteraktif Oyun**: Kullanıcı X veya O seçebilir
- **Akıllı Bot**: Bilgisayar rastgele hamle yapar
- **Görsel Oyun Tahtası**: Konsol üzerinde güzel görünümlü oyun tahtası
- **Kazanma Kontrolü**: Otomatik kazanma durumu tespiti
- **Beraberlik Kontrolü**: Oyun beraberlikle sonuçlanabilir

## 📋 Gereksinimler

- Python 3.6 veya üzeri
- Herhangi bir ek paket gerektirmez (sadece Python standart kütüphaneleri)

## 🛠️ Kurulum

1. Projeyi klonlayın:
```bash
git clone <repository-url>
cd Portfolyo-3
```

2. Gerekli paketleri yükleyin (opsiyonel - zaten standart kütüphaneler):
```bash
pip install -r requirements.txt
```

## 🎯 Kullanım

Oyunu başlatmak için:

```bash
python main.py
```

### Oyun Kuralları:
1. X veya O harfini seçin
2. 1-9 arası bir sayı girerek hamle yapın
3. Bilgisayar sırasını bekleyin
4. Üç aynı harfi yan yana, alt alta veya çapraz dizmeye çalışın

### Oyun Tahtası Düzeni:
```
 1 | 2 | 3 
-----------
 4 | 5 | 6 
-----------
 7 | 8 | 9 
```

## 📁 Proje Yapısı

```
Portfolyo-3/
├── main.py              # Ana oyun döngüsü
├── tic_tac_toe.py      # Oyun mantığı ve sınıfı
├── tac_toe.json        # Oyun durumu verileri
├── requirements.txt     # Gerekli paketler
└── README.md           # Bu dosya
```

## 🔧 Teknik Detaylar

- **main.py**: Oyun ana döngüsünü yönetir
- **tic_tac_toe.py**: `TicTacToe` sınıfını içerir
  - Oyun tahtası yönetimi
  - Kullanıcı girişi doğrulama
  - Bot oyuncu mantığı
  - Kazanma durumu kontrolü
- **tac_toe.json**: Oyun tahtası durumunu JSON formatında saklar

## 🎮 Oyun Özellikleri

- **Hata Yönetimi**: Geçersiz girişler için kullanıcı dostu mesajlar
- **Dinamik Oyun Tahtası**: Her hamle sonrası güncellenen görünüm
- **Akıllı Doğrulama**: Dolu kutular için uyarı sistemi

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 👨‍💻 Geliştirici

Bu proje eğitim amaçlı geliştirilmiştir ve Python programlama dilinin temel kavramlarını göstermektedir.

---

# 🎮 Tic Tac Toe (XOX) Game

This project is a simple Tic Tac Toe (XOX) game developed using Python. The game is played between the user and the computer.

## 🚀 Features

- **Interactive Game**: User can choose X or O
- **Smart Bot**: Computer makes random moves
- **Visual Game Board**: Beautiful game board on console
- **Win Detection**: Automatic win condition detection
- **Draw Detection**: Game can end in a draw

## 📋 Requirements

- Python 3.6 or higher
- No additional packages required (only Python standard libraries)

## 🛠️ Installation

1. Clone the project:
```bash
git clone <repository-url>
cd Portfolyo-3
```

2. Install required packages (optional - already standard libraries):
```bash
pip install -r requirements.txt
```

## 🎯 Usage

To start the game:

```bash
python main.py
```

### Game Rules:
1. Choose X or O letter
2. Make a move by entering a number between 1-9
3. Wait for computer's turn
4. Try to get three same letters in a row, column, or diagonal

### Game Board Layout:
```
 1 | 2 | 3 
-----------
 4 | 5 | 6 
-----------
 7 | 8 | 9 
```

## 📁 Project Structure

```
Portfolyo-3/
├── main.py              # Main game loop
├── tic_tac_toe.py      # Game logic and class
├── tac_toe.json        # Game state data
├── requirements.txt     # Required packages
└── README.md           # This file
```

## 🔧 Technical Details

- **main.py**: Manages the main game loop
- **tic_tac_toe.py**: Contains the `TicTacToe` class
  - Game board management
  - User input validation
  - Bot player logic
  - Win condition checking
- **tac_toe.json**: Stores game board state in JSON format

## 🎮 Game Features

- **Error Handling**: User-friendly messages for invalid inputs
- **Dynamic Game Board**: Updated view after each move
- **Smart Validation**: Warning system for occupied boxes

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Developer

This project was developed for educational purposes and demonstrates basic concepts of the Python programming language.

---

## 🎯 Made with ❤️ by [WATSONSK14]

**Tic Tac Toe Game**  

---

**GitHub**: [@WATSONSK14](https://github.com/WATSONSK14)  

