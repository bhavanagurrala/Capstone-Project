import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"
import tf_keras as keras
import tensorflow as tf

import os
import sys

# Setup logging to see detailed errors if any
# (Keras 3 might output to stderr)

try:
    print(f"Keras version: {keras.__version__}")
    model_path = 'Training/model/Leaf Deases(96,88).h5'
    if not os.path.exists(model_path):
        print(f"Model file not found at {model_path}")
        sys.exit(1)
        
    print(f"Loading model from {model_path}...")
    model = keras.models.load_model(model_path)
    print("Model loaded successfully!")
    model.summary()
except Exception as e:
    print(f"Error loading model: {e}")
    import traceback
    traceback.print_exc()
