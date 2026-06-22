# Detección de Billetes Peruanos con YOLOv8

Proyecto de visión artificial para la detección y clasificación de billetes peruanos utilizando YOLOv8.

## 📋 Descripción

Este proyecto implementa modelos de detección de objetos basados en YOLOv8 (v8n, v8s, v8m) para identificar y localizar billetes de la moneda peruana en imágenes y video en tiempo real.

## 📁 Estructura del Proyecto

```
├── Banknotes Peruvian.v3i.yolov8/    # Dataset de billetes peruanos (Roboflow)
│   ├── train/                        # Datos de entrenamiento
│   ├── valid/                        # Datos de validación
│   ├── test/                         # Datos de prueba
│   └── data.yaml                     # Configuración del dataset
├── sin dataset/                      # Scripts auxiliares
├── runs/                             # Resultados de entrenamientos
├── train_billetes.py                 # Script de entrenamiento base
├── train_billetes_yolov8s.py         # Entrenamiento YOLOv8 Small
├── train_billetes_yolov8m.py         # Entrenamiento YOLOv8 Medium
├── yolo_billetes_webcam.py           # Detección en tiempo real (webcam)
├── prueba_billetes.py                # Script de prueba
└── README.md                         # Este archivo
```

## 🚀 Requisitos

- Python 3.8+
- CUDA (recomendado para GPU)
- Dependencias en `requirements.txt`

## 📦 Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/TU_USUARIO/deteccion-billetes-peru.git
cd deteccion-billetes-peru
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## 🎯 Uso

### Entrenar modelo
```bash
python train_billetes_yolov8m.py
```

### Detección en tiempo real
```bash
python yolo_billetes_webcam.py
```

### Pruebas
```bash
python prueba_billetes.py
```

## 📊 Modelos Disponibles

- **YOLOv8n**: Modelo nano (más rápido, menos preciso)
- **YOLOv8s**: Modelo small (balance entre velocidad y precisión)
- **YOLOv8m**: Modelo medium (más preciso, más lento)

## 🔧 Configuración

Editar `data.yaml` para personalizar la configuración del dataset.

## 📝 Dataset

Dataset de billetes peruanos obtenido de Roboflow.

## ✨ Características

- Detección en tiempo real con webcam
- Múltiples arquitecturas de YOLOv8
- Dataset anotado con billetes peruanos
- Scripts de entrenamiento y evaluación

## 📄 Licencia

Este proyecto está bajo licencia MIT.

## 👤 Autor

Universidad Nacional del Altiplano (UNA) - Puno
Semestre X - Visión Artificial

---

**Nota**: Los modelos entrenados (.pt) se encuentran en la carpeta `runs/` después del entrenamiento.
