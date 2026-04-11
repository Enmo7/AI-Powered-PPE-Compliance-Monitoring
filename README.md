# 🦺 AI Safety Kit Monitor — PPE Compliance Detection System

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![YOLOv12](https://img.shields.io/badge/YOLOv12-Ultralytics-orange?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-2.x-lightgrey?style=flat-square&logo=flask)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

An **AI-powered Personal Protective Equipment (PPE) detection system** built for real-time safety compliance monitoring on construction sites. The system leverages a custom-trained **YOLOv12** model to detect both the presence and absence of critical safety gear, providing instant visual feedback through a modern web dashboard.

---

## 📸 Demo

![val_batch2_pred](https://github.com/user-attachments/assets/f09bc04c-0caa-4be9-8992-699567a9ebd5)
![val_batch2_pred (1)](https://github.com/user-attachments/assets/82a1c397-5b51-4aa5-8df5-83daa520c972)
![val_batch2_labels](https://github.com/user-attachments/assets/3aea8414-528d-44a2-a4e7-747f8b1dbd3c)
![val_batch1_pred](https://github.com/user-attachments/assets/5cc05f51-0100-40d5-8129-aaae63c92fd7)
![val_batch1_labels](https://github.com/user-attachments/assets/a28999bc-3780-4325-bcbb-c18b3f5e99d4)
![val_batch0_labels](https://github.com/user-attachments/assets/5df6cd83-3d11-48b2-a4ea-bb7818e60978)
![train_batch2](https://github.com/user-attachments/assets/7a4c7e98-6b98-4fd8-aecc-125c5768661d)
![train_batch1](https://github.com/user-attachments/assets/1c8b8160-3440-4e54-9c19-be0433a8b433)
![train_batch0](https://github.com/user-attachments/assets/d812f1fb-ee5a-4b57-8049-9a522e2dc2b8)


---

## 🎯 Features

- **Real-time PPE Detection** — Identifies 11 object classes covering full safety compliance scenarios
- **Dual Positive/Negative Labeling** — Detects both *worn* equipment and explicitly flags *missing* items
- **Web Dashboard** — Clean, industrial-themed UI built with vanilla JS and served via Flask
- **Instant Statistics Panel** — Color-coded breakdown of detected vs. missing equipment per image
- **Base64 Image Response** — No disk I/O for processed images; everything served in-memory
- **Drag & Drop Upload** — Intuitive image upload interface

---

## 🗂️ Detected Classes

| ID | Class | Type |
|----|-------|------|
| 0 | `Helmet` | ✅ Positive |
| 1 | `Gloves` | ✅ Positive |
| 2 | `Vest` | ✅ Positive |
| 3 | `Boots` | ✅ Positive |
| 4 | `Goggles` | ✅ Positive |
| 5 | `none` | ➖ Neutral |
| 6 | `Person` | ➖ Neutral |
| 7 | `no_helmet` | ❌ Negative |
| 8 | `no_goggle` | ❌ Negative |
| 9 | `no_gloves` | ❌ Negative |
| 10 | `no_boots` | ❌ Negative |

---

## 🧠 Model Performance

The YOLOv12 model was trained for **20 epochs** on a curated construction site dataset.

| Metric | Final Value |
|--------|-------------|
| mAP@50 | ~0.63 |
| mAP@50-95 | ~0.32 |
| Precision | ~0.65 |
| Recall | ~0.63 |
| Train Box Loss | ~1.40 |
| Val Box Loss | ~1.68 |

> All three training losses (box, cls, dfl) show consistent downward trends across epochs, with validation metrics steadily improving — indicating a well-converging model with no significant overfitting.

---

## 🗃️ Dataset

The dataset was manually curated to address a key challenge: finding images where workers wear **all** required PPE simultaneously is rare. The dataset covers:

- Diverse construction environments (outdoor sites, scaffolding, electrical infrastructure, tunnels)
- Various lighting conditions (daylight, overcast, indoor/shadow)
- Multiple worker positions and angles
- Both compliant (full PPE) and non-compliant (partial/missing PPE) scenarios
- A wide variety of vest and helmet colors across different companies and regions

---

## 🏗️ Project Structure

```
├── app.py                  # Flask backend — inference endpoint
├── best.pt                 # Trained YOLOv12 weights (place here)
├── templates/
│   └── index.html          # Main dashboard HTML
├── static/
│   ├── css/
│   │   └── style.css       # Industrial dark theme
│   └── js/
│       └── script.js       # Frontend logic & API calls
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.8+
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-safety-kit-monitor.git
cd ai-safety-kit-monitor
```

### 2. Install Dependencies

```bash
pip install flask ultralytics opencv-python numpy
```

### 3. Add Model Weights

Place your trained `best.pt` file in the root project directory:

```
ai-safety-kit-monitor/
└── best.pt   ← here
```

### 4. Run the Server

```bash
python app.py
```

The dashboard will be available at: **`http://localhost:5000`**

---

## 🚀 Usage

1. Open `http://localhost:5000` in your browser
2. Click the upload area or drag & drop a construction site image
3. Click **"Analyze Image"**
4. View the annotated result image with bounding boxes
5. Read the **Detection Statistics** panel — items in **red** indicate missing/non-compliant PPE

---

## 🔌 API Reference

### `POST /detect`

Runs YOLOv12 inference on an uploaded image.

**Request:**
```
Content-Type: multipart/form-data
Body: image (file)
```

**Response:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQ...",
  "stats": {
    "Helmet": 2,
    "Vest": 3,
    "no_gloves": 1
  }
}
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Object Detection | YOLOv12 (Ultralytics) |
| Backend | Flask (Python) |
| Image Processing | OpenCV, NumPy |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Model Training | PyTorch (via Ultralytics) |

---

## 🔮 Future Improvements

- [ ] Real-time webcam / RTSP stream support
- [ ] Multi-person compliance summary report (PDF export)
- [ ] Alert system (email/SMS) on violation detection
- [ ] Worker tracking across frames with unique IDs
- [ ] Confidence threshold slider in the UI
- [ ] REST API authentication for production deployment
- [ ] Docker containerization
