# IoT-Enabled Smart Agriculture Monitoring System

An academic project focused on combining **Internet of Things (IoT)**, **YOLOv11**, **Deep Learning**, and **AWS Cloud** to support smart agriculture monitoring and leaf-disease identification.

> **Project status:** Documentation and repository setup in progress. Source code, hardware integration, dataset details, trained weights, and measured results will be added after they are available and verified.

## Project Overview

The goal of this project is to explore how IoT-based field monitoring and deep-learning image analysis can assist agricultural monitoring. The planned system brings together sensor data, leaf images, a YOLOv11-based detection workflow, and cloud services.

## Objectives

- Explore IoT-based collection of agricultural/environmental parameters.
- Develop a workflow for identifying plant leaf diseases from images using YOLOv11.
- Use AWS Cloud as the planned cloud platform for storing or processing project data.
- Present monitoring and detection information in a useful way for users.

## Planned System Workflow

1. IoT sensors collect selected field parameters.
2. Leaf images are captured or provided to the image-analysis component.
3. A YOLOv11 model processes images for the target leaf-disease classes.
4. Results and relevant monitoring data are intended to be made available through the cloud layer.
5. A user-facing interface can display the available information.

*The exact sensors, disease classes, AWS services, and deployment workflow will be documented once the implementation is finalized.*

## Technology Areas

| Area | Technology |
|---|---|
| Object detection | YOLOv11 |
| Machine learning | Deep Learning |
| Field monitoring | IoT |
| Cloud platform | AWS |
| Programming | Python (planned / subject to implementation) |

## Repository Structure

The repository will grow as the implementation is added. A suggested structure is:

```text
IoT-Smart-Agriculture-Monitoring/
├── README.md
├── docs/
│   └── project-plan.md
├── dataset/             # Add dataset references; avoid large files in Git
├── models/              # Add model configuration/weights when available
├── src/                 # Application and model source code
├── tests/
└── requirements.txt     # Add verified dependencies
```

## Getting Started

This repository currently contains project documentation only. Setup and run instructions will be added after the source code and verified dependencies are uploaded.

## Dataset and Model

Dataset source, class labels, train/validation/test split, training configuration, evaluation metrics, and model weights are **not yet published in this repository**. They will be documented when available.

## Results

No accuracy, precision, recall, mAP, or performance figures are claimed at this stage. Verified evaluation results will be added after model testing.

## Future Work

- Add the implemented IoT sensor module and data format.
- Add dataset preparation and YOLOv11 training/inference code.
- Document AWS services and deployment steps actually used.
- Add screenshots, sample predictions, and evaluation results.
- Add tests and reproducible setup instructions.

## Author

**Sivabalan M**  
Aspiring Software Developer

- GitHub: [sivabalan-m10](https://github.com/sivabalan-m10)
- LinkedIn: [Sivabalan M](https://linkedin.com/in/sivabalan-m-375539299)
- Portfolio: [View Portfolio](https://musical-tanuki-eca031.netlify.app/)

---

If you use or reference this project, please check the repository for updates as implementation details are added.
