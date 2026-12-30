# 🚇 Tunnel Digital Twin: AI Real-Time Monitoring

A learning project based on the review paper below. It is **not** the authors' code, and all data here is **simulated**.

> Afrazi M, Jahed Armaghani D, Afrazi H, Fattahi H, Samui P. *Real-time monitoring of tunnel structures using digital twin and artificial intelligence: a short overview.* Deep Underground Science and Engineering. [doi:10.1002/dug2.70029](https://doi.org/10.1002/dug2.70029). Open access, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The text below is a summary in new words, and the diagrams are newly drawn.

![Digital twin](tunnel_twin.gif)

## Paper summary

### Why
Manual inspections and fixed instruments (inclinometers, crack gauges, strain gauges) are slow, subjective, limited in coverage and mostly reactive. AI and digital twins (DT) aim for continuous, proactive maintenance.

### AI techniques
![AI, ML, DL](ai_ml_dl.gif)

| Technique | Use in tunnels |
|---|---|
| Supervised learning (SVM, decision tree, random forest, neural net) | Classify normal or damaged readings |
| Unsupervised learning (clustering, outliers, dimension reduction) | Find unknown anomalies |
| Reinforcement learning | Improve maintenance policy |
| Computer vision (CNN, detection, segmentation) | Cracks, deformation, corrosion |
| Sensor fusion | Combine strain, vibration, temperature, humidity |
| Explainability (SHAP, LIME) | Show why a model raised an alert |

### Digital twin
A DT has a virtual model (FEA, CFD), live sensor and IoT data, and analytics. It supports predictive maintenance, performance optimisation, scenario and emergency analysis.

![DT loop](dt_loop.gif)

### Applications
Structural health (cracks, deformation, remaining life) and geotechnical monitoring (inclinometers, piezometers, tiltmeters, risk assessment).

### Pros and cons
| | Advantages | Disadvantages |
|---|---|---|
| DT | Early warning, simulation, better decisions | High cost, data integration, model upkeep |
| AI | Fast, less subjective, adaptive | Needs quality data, black box, heavy compute |

### Challenges and remedies
| Challenge | Remedy |
|---|---|
| Little labelled data | Augmentation, GANs, physics simulation |
| Black-box models | Explainable AI |
| Scale and compute | Edge, cloud, federated learning |
| Changing conditions | Continuous and adaptive learning |
| Trust and safety | Standards and regulation |
| DT data formats | Standard interfaces |
| DT accuracy | Physics plus ML, field validation |
| DT security | Encryption, access control, audits |
| DT drifting from the real asset | Automated updates and recalibration |

### Future work
Graph neural networks, Transformers, self-powered and quantum sensors, Bayesian fusion, edge computing, blockchain data sharing, green AI and disaster resilience.

## This project
```mermaid
flowchart LR
  S[Sensors] --> C[C++ edge] --> G[Go gateway] --> D[(SQL)] --> P[Python ML] --> W[Web dashboard]
```
The diagram shows the intended design; the parts are separate examples and are not yet wired together.

## Results (simulated data)
![Sensors](sensors_3d.gif)
![Scores](model_scores.gif)

| Model | Accuracy | F1 |
|---|---|---|
| Random forest (sensors) | 0.991 | 0.941 |
| Isolation forest (unsupervised) | 0.963 | 0.767 |
| Neural net on crack images | 0.993 | 0.992 |

These scores only show that the code works on easy synthetic data. They say nothing about real tunnels. The crack model is a three-layer network on Sobel features, not a CNN.

## Run
```bash
pip install -r requirements.txt
python pipeline.py   # data, cleaning, models, GIFs
node server.js       # http://localhost:3000
```
