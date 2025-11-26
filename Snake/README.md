# VENOM-3.o 🐍

**AI-Powered Snake Classification System**

A modern web application that classifies snakes from uploaded images, providing detailed information about the snake species, venom status, venom impact on humans, and essential safety precautions.

![VENOM-3.o](https://img.shields.io/badge/Version-3.0.0-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![React](https://img.shields.io/badge/React-18.2-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

- 🖼️ **Image-Based Classification** - Upload images to identify snake species
- ⚠️ **Venom Detection** - Automatically determines if a snake is venomous or non-venomous
- 📊 **Comprehensive Information** - Provides:
  - Snake common and scientific name
  - Venomous status indicator
  - Detailed venom impact on humans
  - Safety precautions and first aid guidance
  - Habitat information
  - Geographic distribution
- 🌙 **Modern Dark Mode UI** - Beautiful, responsive dark theme interface
- ⚡ **Fast & Responsive** - Built with React and Flask for optimal performance
- 📱 **Mobile Friendly** - Fully responsive design

## 🛠️ Technology Stack

### Frontend
- **React 18** - Modern UI library
- **Tailwind CSS** - Utility-first CSS framework
- **Vite** - Fast build tool and dev server

### Backend
- **Flask** - Python web framework
- **SQLite** - Lightweight database
- **Flask-CORS** - Cross-origin resource sharing

### Architecture
- RESTful API design
- Modular route structure
- Database models with ORM-like interface

## 📁 Project Structure

```
venom-3.0/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── package.json           # Node.js dependencies
├── vite.config.js         # Vite configuration
├── tailwind.config.js     # Tailwind CSS configuration
├── postcss.config.js      # PostCSS configuration
├── index.html             # HTML entry point
├── .gitignore            # Git ignore file
│
├── models/               # Database models
│   ├── __init__.py
│   └── database.py       # Database initialization and queries
│
├── routes/               # API routes
│   ├── __init__.py
│   ├── classify.py       # Classification endpoint
│   └── snakes.py         # Snake data endpoints
│
├── src/                  # React source code
│   ├── main.jsx          # React entry point
│   ├── App.jsx           # Main app component
│   ├── App.css           # App styles
│   ├── index.css         # Global styles
│   └── components/       # React components
│       ├── Header.jsx
│       ├── Footer.jsx
│       └── SnakeClassifier.jsx
│
└── frontend/             # Built frontend (generated)
    └── build/
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+**
- **Node.js 16+**
- **npm** or **yarn**

### Installation Steps

#### 1. Clone or Download the Project

```bash
git clone <repository-url>
cd Snake
```

#### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

#### 3. Install Node.js Dependencies

```bash
npm install
```

#### 4. Build the Frontend

```bash
npm run build
```

#### 5. Initialize Database

The database will be automatically initialized when you first run the app.

#### 6. Run the Application

```bash
python app.py
```

The app will be available at `http://localhost:5000`

## 🧪 Development Mode

For development with hot reload:

### Terminal 1 - Backend
```bash
python app.py
```

### Terminal 2 - Frontend
```bash
npm run dev
```

Frontend will run on `http://localhost:5173` with automatic reloading.

## 📡 API Endpoints

### `POST /api/classify`
Classify a snake from an uploaded image.

**Request:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

**Response:**
```json
{
  "success": true,
  "result": {
    "snake_name": "King Cobra",
    "scientific_name": "Ophiophagus hannah",
    "venomous": true,
    "venom_impact": "HIGH - Neurotoxic venom...",
    "precautions": "1. Keep distance...",
    "habitat": "Dense highland forests...",
    "distribution": "Southeast Asia, India..."
  }
}
```

### `GET /api/snakes`
Get all snakes in the database.

**Response:**
```json
{
  "success": true,
  "count": 10,
  "snakes": [...]
}
```

### `GET /api/snakes/<id>`
Get a specific snake by ID.

### `GET /api/snakes/search?name=<name>`
Search for a snake by name.

## 🐍 Sample Data

The app comes pre-loaded with 10 snake species:

**Venomous:**
- King Cobra
- Rattlesnake
- Black Mamba
- Russell's Viper
- Copperhead
- Eastern Coral Snake
- Inland Taipan

**Non-Venomous:**
- Garter Snake
- Burmese Python
- Boa Constrictor

## 🤖 Machine Learning Integration

Currently, the app uses a mock classification function. To integrate a real ML model:

### Option 1: TensorFlow/Keras

```python
# In routes/classify.py
import tensorflow as tf
from PIL import Image
import numpy as np

model = tf.keras.models.load_model('snake_model.h5')

def classify_snake(image_bytes):
    # Preprocess image
    img = Image.open(io.BytesIO(image_bytes))
    img = img.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Predict
    predictions = model.predict(img_array)
    class_id = np.argmax(predictions[0])
    
    # Map to snake in database
    return get_snake_by_class_id(class_id)
```

### Option 2: PyTorch

```python
import torch
from torchvision import transforms
from PIL import Image

model = torch.load('snake_model.pth')
model.eval()

def classify_snake(image_bytes):
    # Preprocess
    img = Image.open(io.BytesIO(image_bytes))
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
    ])
    img_tensor = transform(img).unsqueeze(0)
    
    # Predict
    with torch.no_grad():
        outputs = model(img_tensor)
        _, predicted = torch.max(outputs, 1)
    
    return get_snake_by_class_id(predicted.item())
```

### Option 3: ONNX Runtime

```python
import onnxruntime as ort
import numpy as np
from PIL import Image

session = ort.InferenceSession("snake_model.onnx")

def classify_snake(image_bytes):
    # Preprocess image
    img = Image.open(io.BytesIO(image_bytes))
    img = img.resize((224, 224))
    img_array = np.array(img).astype(np.float32) / 255.0
    img_array = np.transpose(img_array, (2, 0, 1))
    img_array = np.expand_dims(img_array, axis=0)
    
    # Predict
    inputs = {session.get_inputs()[0].name: img_array}
    outputs = session.run(None, inputs)
    class_id = np.argmax(outputs[0])
    
    return get_snake_by_class_id(class_id)
```

## 🎨 Customization

### Adding More Snakes

Edit `models/database.py` and add entries to the `sample_snakes` list in `init_db()`:

```python
sample_snakes.append(
    ('Snake Name', 'Scientific name', True/False, 
     'Venom impact description', 
     'Precautions list',
     'Habitat info',
     'Distribution info')
)
```

### Changing UI Colors

Edit `tailwind.config.js`:

```javascript
colors: {
  venom: {
    danger: '#your-color',
    warning: '#your-color',
    safe: '#your-color',
  }
}
```

### Modifying Styles

- Global styles: `src/index.css`
- Component styles: Individual component files or `src/App.css`

## 🧪 Testing

### Test API Endpoints

```bash
# Test classification
curl -X POST http://localhost:5000/api/classify \
  -H "Content-Type: application/json" \
  -d '{"image": "base64_encoded_image_here"}'

# Get all snakes
curl http://localhost:5000/api/snakes

# Search snake
curl http://localhost:5000/api/snakes/search?name=cobra
```

## 📦 Deployment

### Replit

1. Upload all project files
2. Run `pip install -r requirements.txt`
3. Run `npm install`
4. Run `npm run build`
5. Run `python app.py`

### Heroku

1. Add `Procfile`:
   ```
   web: python app.py
   ```
2. Deploy using Heroku CLI or GitHub integration

### Docker

```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## ⚠️ Safety Disclaimer

**IMPORTANT**: This application is for **educational purposes only**. 

- Do NOT use this app as the sole method for snake identification
- If you encounter a snake in the wild, keep your distance
- If bitten by ANY snake, seek immediate medical attention
- Always consult wildlife experts for accurate snake identification
- Never attempt to handle wild snakes without proper training

## 🐛 Troubleshooting

### Port Already in Use
```bash
export PORT=5001
python app.py
```

### Frontend Not Loading
- Ensure you've built the frontend: `npm run build`
- Check that `frontend/build/` directory exists

### Database Errors
- Delete `venom_snakes.db` and restart the app
- Check file permissions

### CORS Errors
- Ensure Flask-CORS is installed: `pip install flask-cors`
- Check CORS configuration in `app.py`

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add more snake species
- Improve classification accuracy
- Enhance UI/UX
- Add new features

## 📞 Support

For issues, questions, or suggestions, please open an issue on the repository.

---

**VENOM-3.o** - Stay safe, stay informed! 🐍

*Remember: When in doubt, assume a snake is venomous and keep your distance.*
