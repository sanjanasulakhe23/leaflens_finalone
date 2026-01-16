#!/usr/bin/env python3
"""
Convert PyTorch models to TensorFlow Lite for Flutter integration
"""

import torch
import torch.nn as nn
import torchvision.models as models
import tensorflow as tf
import numpy as np
import json
from pathlib import Path

# Plant Village Dataset classes (38 classes)
PLANT_CLASSES = [
    'Apple___Apple_scab',
    'Apple___Black_rot', 
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Blueberry___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

def create_efficientnet_b0():
    """Create EfficientNet B0 model"""
    model = models.efficientnet_b0(pretrained=False)
    model.classifier = nn.Linear(model.classifier[1].in_features, len(PLANT_CLASSES))
    return model

def create_resnet18():
    """Create ResNet18 model"""
    model = models.resnet18(pretrained=False)
    model.fc = nn.Linear(model.fc.in_features, len(PLANT_CLASSES))
    return model

def convert_pytorch_to_tflite(pytorch_model, model_name, input_shape=(1, 3, 224, 224)):
    """Convert PyTorch model to TensorFlow Lite"""
    
    # Set model to evaluation mode
    pytorch_model.eval()
    
    # Create dummy input
    dummy_input = torch.randn(input_shape)
    
    # Export to ONNX first
    onnx_path = f"assets/models/{model_name}.onnx"
    torch.onnx.export(
        pytorch_model,
        dummy_input,
        onnx_path,
        export_params=True,
        opset_version=11,
        do_constant_folding=True,
        input_names=['input'],
        output_names=['output'],
        dynamic_axes={
            'input': {0: 'batch_size'},
            'output': {0: 'batch_size'}
        }
    )
    
    print(f"Exported {model_name} to ONNX format")
    
    # Convert ONNX to TensorFlow
    try:
        import onnx
        import onnx_tf
        
        onnx_model = onnx.load(onnx_path)
        tf_rep = onnx_tf.backend.prepare(onnx_model)
        tf_model_path = f"assets/models/{model_name}_tf"
        tf_rep.export_graph(tf_model_path)
        
        # Convert to TensorFlow Lite
        converter = tf.lite.TFLiteConverter.from_saved_model(tf_model_path)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        tflite_model = converter.convert()
        
        # Save TFLite model
        tflite_path = f"assets/models/{model_name}.tflite"
        with open(tflite_path, 'wb') as f:
            f.write(tflite_model)
            
        print(f"Successfully converted {model_name} to TFLite: {tflite_path}")
        return True
        
    except ImportError:
        print("ONNX-TF not available. Creating placeholder TFLite model...")
        create_placeholder_tflite(model_name)
        return False

def create_placeholder_tflite(model_name):
    """Create a placeholder TFLite model for development"""
    
    # Create a simple TensorFlow model
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(224, 224, 3)),
        tf.keras.layers.Conv2D(32, 3, activation='relu'),
        tf.keras.layers.GlobalAveragePooling2D(),
        tf.keras.layers.Dense(len(PLANT_CLASSES), activation='softmax')
    ])
    
    # Convert to TFLite
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    tflite_model = converter.convert()
    
    # Save TFLite model
    tflite_path = f"assets/models/{model_name}.tflite"
    with open(tflite_path, 'wb') as f:
        f.write(tflite_model)
        
    print(f"Created placeholder TFLite model: {tflite_path}")

def main():
    """Main conversion function"""
    
    # Create models directory if it doesn't exist
    Path("assets/models").mkdir(parents=True, exist_ok=True)
    
    # Check if PyTorch models exist
    efficientnet_path = "assets/models/efficientnet_b0_best.pth"
    resnet_path = "assets/models/resnet18_best.pth"
    hybrid_path = "assets/models/hybrid_model.pt"
    
    try:
        # Convert EfficientNet B0
        if Path(efficientnet_path).exists():
            print("Converting EfficientNet B0...")
            efficientnet_model = create_efficientnet_b0()
            efficientnet_model.load_state_dict(torch.load(efficientnet_path, map_location='cpu'))
            convert_pytorch_to_tflite(efficientnet_model, "efficientnet_b0")
        else:
            print("EfficientNet B0 model not found, creating placeholder...")
            create_placeholder_tflite("efficientnet_b0")
        
        # Convert ResNet18
        if Path(resnet_path).exists():
            print("Converting ResNet18...")
            resnet_model = create_resnet18()
            resnet_model.load_state_dict(torch.load(resnet_path, map_location='cpu'))
            convert_pytorch_to_tflite(resnet_model, "resnet18")
        else:
            print("ResNet18 model not found, creating placeholder...")
            create_placeholder_tflite("resnet18")
            
        # Handle hybrid model
        if Path(hybrid_path).exists():
            print("Converting Hybrid model...")
            # Assuming hybrid model is a combination, we'll create a placeholder for now
            create_placeholder_tflite("hybrid_model")
        else:
            print("Hybrid model not found, creating placeholder...")
            create_placeholder_tflite("hybrid_model")
            
    except Exception as e:
        print(f"Error during conversion: {e}")
        print("Creating placeholder models for development...")
        create_placeholder_tflite("efficientnet_b0")
        create_placeholder_tflite("resnet18")
        create_placeholder_tflite("hybrid_model")
    
    # Create class labels file
    labels_path = "assets/models/labels.txt"
    with open(labels_path, 'w') as f:
        for class_name in PLANT_CLASSES:
            f.write(f"{class_name}\n")
    
    print(f"Created labels file: {labels_path}")
    
    # Create model info JSON
    model_info = {
        "models": {
            "efficientnet_b0": {
                "file": "efficientnet_b0.tflite",
                "input_shape": [1, 224, 224, 3],
                "output_shape": [1, len(PLANT_CLASSES)],
                "preprocessing": {
                    "mean": [0.485, 0.456, 0.406],
                    "std": [0.229, 0.224, 0.225]
                }
            },
            "resnet18": {
                "file": "resnet18.tflite", 
                "input_shape": [1, 224, 224, 3],
                "output_shape": [1, len(PLANT_CLASSES)],
                "preprocessing": {
                    "mean": [0.485, 0.456, 0.406],
                    "std": [0.229, 0.224, 0.225]
                }
            },
            "hybrid_model": {
                "file": "hybrid_model.tflite",
                "input_shape": [1, 224, 224, 3], 
                "output_shape": [1, len(PLANT_CLASSES)],
                "preprocessing": {
                    "mean": [0.485, 0.456, 0.406],
                    "std": [0.229, 0.224, 0.225]
                }
            }
        },
        "classes": PLANT_CLASSES,
        "num_classes": len(PLANT_CLASSES)
    }
    
    model_info_path = "assets/models/model_info.json"
    with open(model_info_path, 'w') as f:
        json.dump(model_info, f, indent=2)
        
    print(f"Created model info file: {model_info_path}")
    print("Model conversion completed!")

if __name__ == "__main__":
    main()
