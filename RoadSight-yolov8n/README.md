---
license: agpl-3.0
pipeline_tag: object-detection
library_name: ultralytics
datasets:
- dronefreak/RDD2022
tags:
- object-detection
- detectionbench
- ultralytics
- pytorch
- computer-vision
- road-damage
- pavement-distress
- infrastructure
- pothole-detection
- autonomous-driving
metrics:
- map50
- map50-95
- precision
- recall
base_model: Ultralytics/YOLOv8
model-index:
- name: YOLOv8n Finetuned on RDD2022 Road Damage
  results:
  - task:
      type: object-detection
      name: Object Detection
    dataset:
      name: RDD2022 Road Damage
      type: dronefreak/RDD2022
    metrics:
    - type: mAP50
      value: 58.8
      name: mAP@50 (test split)
    - type: mAP50-95
      value: 32.05
      name: mAP@50-95 (test split)
    - type: precision
      value: 62.03
      name: Precision (test split)
    - type: recall
      value: 56.08
      name: Recall (test split)
    source:
      url: https://github.com/dronefreak/DetectionBench
      name: DetectionBench
---

# YOLOv8n Finetuned on RDD2022 Road Damage

Fine-tuned on [**RDD2022 Road Damage**](https://huggingface.co/datasets/dronefreak/RDD2022) with [DetectionBench](https://github.com/dronefreak/DetectionBench). All models in the zoo below share one recipe and evaluation.

<p align="center">
  <img src="rdd2022_yolov8n_showcase.jpg" alt="RDD2022 Road Damage Detection Demo" width="900">
</p>

| mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Params | FLOPs |
| --- | ---: | ---: | ---: | ---: | ---: |
| 58.8 | 32.05 | 62.03 | 56.08 | 3.2M | 8.7B @ 640 px |

*Test split at 640 px, Ultralytics `val` (conf 0.001, IoU 0.7). Precision/recall are at the best-F1 confidence.*

## Quick start

```python
# pip install ultralytics huggingface_hub
from huggingface_hub import hf_hub_download
from ultralytics import YOLO

model = YOLO(hf_hub_download("dronefreak/rdd2022-yolov8n", "best.pt"))
results = model.predict("image.jpg", conf=0.25)
results[0].show()
```

## RDD2022 Road Damage model zoo

All rows use the DetectionBench recipe on the test split. Compare families on mAP; precision/recall follow each framework's best-F1 convention.

| Model | mAP@50 | mAP@50-95 | Precision | Recall |
| --- | ---: | ---: | ---: | ---: |
| RF-DETR Medium | 65.08 | 36.02 | 71.18 | 55.98 |
| RF-DETR Small | 64.71 | 35.73 | 65.69 | 59.41 |
| YOLOv8m | 62.03 | 34.08 | 65.61 | 57.42 |
| YOLOv8s | 61.45 | 33.53 | 64.55 | 57.18 |
| YOLO26s | 61.27 | 33.3 | 64.42 | 57.13 |
| YOLO26m | 61.24 | 33.38 | 63.7 | 57.27 |
| RF-DETR Nano | 60.85 | 33.22 | 65.49 | 54.3 |
| **YOLOv8n** | **58.8** | **32.05** | **62.03** | **56.08** |

## Per-class results

| Class | mAP@50 | mAP@50-95 |
| --- | ---: | ---: |
| longitudinal_crack | 52.74 | 28.56 |
| transverse_crack | 50.57 | 24.24 |
| alligator_crack | 61.13 | 31.92 |
| pothole | 70.76 | 43.48 |

![Confusion matrix](confusion_matrix_normalized.png)

## Training

50 epochs, patience 10 · batch 32 · 640 px · Adam, lr 0.001 · seed 0

## Notes

* Not comparable to the official CRDDC2022 leaderboard: the challenge test set has no public labels, so the `test` split here is a held-out 15% slice (70/15/15 split) of the publicly-labelled images, merged across countries -- scores are only comparable between the models listed in this card's Model Zoo.
* Class imbalance: `longitudinal_crack` (44.0%) is the most common class, while `pothole` (18.1%) and `alligator_crack` (17.9%) are the rarest of the four -- per-class accuracy differs noticeably between them.
* Four-class taxonomy only: the source data's 5th "other" bucket (block cracks, road repairs and country-specific codes, ~6.5k boxes) was dropped to match the four damage types the CRDDC2022 challenge scores, so those damage types are not detected.
* Sparse, thin targets: about a third of images contain no in-taxonomy damage (clean-road frames), with 1.5 boxes per image on average, and cracks are thin structures that are easily lost when large frames (some over 4000 pixels wide) are downscaled to the model's input size.
* Uneven country and imaging-setup mix: the images come from six countries and several capture setups (smartphone, dashboard camera, drone) in very different proportions, so performance can vary substantially by country and generalization to unseen regions or damage conventions is untested.
* Share-alike data: the RDD2022 images are CC BY-SA 4.0 -- see the dataset link above for attribution and the dataset card for the full terms.

## Citation

If you use this model in your research, please consider citing the dataset and the model architecture:

```
@article{arya2022rdd2022,
  title = {RDD2022: A multi-national image dataset for automatic Road Damage Detection},
  author = {Arya, Deeksha and Maeda, Hiroya and Ghosh, Sanjay Kumar and Toshniwal, Durga and Sekimoto, Yoshihide},
  journal = {arXiv preprint arXiv:2209.08538},
  year = {2022}
}
```

```bibtex
No official YOLOv8 research paper has been published by Ultralytics; this is their own recommended software citation instead:

@software{jocher2023yolov8,
  author = {Glenn Jocher and Ayush Chaurasia and Jing Qiu},
  title = {Ultralytics YOLOv8},
  version = {8.0.0},
  year = {2023},
  url = {https://github.com/ultralytics/ultralytics},
  license = {AGPL-3.0}
}
```
