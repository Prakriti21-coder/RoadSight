# 🚧 RoadSight – AI-Powered Road Damage Detection

### By Team SurakshaX | Pan-IIT Hackathon

**Seeing the damage. Securing the journey.**

RoadSight is a computer vision-based road damage detection initiative that uses a pretrained YOLOv8n object detection model to identify road surface defects from images.

The project aims to support smarter road inspection, improve road-condition monitoring, and contribute towards safer infrastructure through AI.

---

## 🎯 Project Overview

Road damage such as potholes and cracks can create serious challenges for road safety and infrastructure maintenance.

Traditional road inspection often requires manual observation and reporting. RoadSight explores how computer vision can help automate the identification of visible road defects.

Users can provide road images, and the underlying object detection model identifies potential damage regions using bounding boxes and confidence scores.

## 🔍 Damage Categories

The underlying RoadSight model supports four road damage categories:

| Class | Description |
|---|---|
| D00 | Longitudinal Cracks |
| D10 | Transverse Cracks |
| D20 | Alligator Cracks |
| D40 | Potholes |

## 🧠 AI Model Architecture

- Model: YOLOv8n
- Task: Object Detection
- Framework: Ultralytics
- Backend: PyTorch
- Model weights: Pretrained `best.pt`
- Dataset: https://huggingface.co/datasets/Prakriti-21/RoadSight_Dataset

## ⚙️ Technology Stack

- Python
- YOLOv8
- PyTorch
- OpenCV
- Ultralytics
- Hugging Face
- Git & GitHub

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Prakriti21-coder/RoadSight.git
cd RoadSight
```

### 2. Install dependencies

```bash
pip install ultralytics opencv-python torch
```

### 3. Load the pretrained model

```python
from ultralytics import YOLO

model = YOLO("PATH_TO_BEST_PT")

results = model.predict(
    source="road_image.jpg",
    conf=0.25
)

results[0].show()
```

Replace `PATH_TO_BEST_PT` with the actual location of the downloaded `best.pt` file in this repository.

## 📊 Project Objectives

- Automate the visual identification of road damage.
- Detect potholes and different types of cracks.
- Explore AI-assisted road inspection.
- Investigate adaptation to Indian road conditions.
- Build towards intelligent road infrastructure monitoring.

## 🔭 Future Scope

- Indian road-specific model fine-tuning.
- Real-time road damage detection through video.
- GPS-based damage location tagging.
- Road damage severity assessment.
- Interactive road-condition monitoring dashboard.
- Integration with road maintenance and reporting systems.


## 👥 Team

**Team SurakshaX**

Project: RoadSight  
Event: Pan-IIT Hackathon

---

*RoadSight – Towards smarter roads and safer journeys.*
