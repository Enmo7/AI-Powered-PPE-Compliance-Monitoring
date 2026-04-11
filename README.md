# 🦺 AI Safety Kit Monitor — PPE Compliance Detection System

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-orange?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-2.x-lightgrey?style=flat-square&logo=flask)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

An **AI-powered Personal Protective Equipment (PPE) detection system** built for real-time safety compliance monitoring on construction sites. The system leverages a custom-trained **YOLOv8** model to detect both the presence and absence of critical safety gear, providing instant visual feedback through a modern web dashboard.

---

## 📸 Demo

| Training Batches | Validation Predictions |
|:---:|:---:|
| ![train](https://i.imgur.com/placeholder1.png) | ![val](https://i.imgur.com/placeholder2.png) |

> Upload any construction site image through the dashboard and get real-time PPE compliance analysis in seconds.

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

The YOLOv8 model was trained for **20 epochs** on a curated construction site dataset.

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
├── best.pt                 # Trained YOLOv8 weights (place here)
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

Runs YOLOv8 inference on an uploaded image.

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
| Object Detection | YOLOv8 (Ultralytics) |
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

---

## 🤝 Contributing

Contributions are welcome! Please open an issue first to discuss what you'd like to change. Pull requests should target the `dev` branch.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) for the detection framework
- The open-source construction safety community for dataset inspiration
- All contributors who helped curate and label the dataset
