#!/usr/bin/env python3
import sys
print("Python version:", sys.version)

try:
    import numpy as np
    print("NumPy version:", np.__version__)
    print("NumPy location:", np.__file__)
    
    # Test basic functionality
    arr = np.array([1, 2, 3, 4, 5])
    print("Basic NumPy test successful:", arr)
    
    # Test array operations
    result = np.mean(arr)
    print("NumPy mean calculation:", result)
    
except ImportError as e:
    print("ERROR: Cannot import NumPy:", e)
except Exception as e:
    print("ERROR: NumPy functionality issue:", e)

try:
    import cv2
    print("OpenCV version:", cv2.__version__)
    print("OpenCV location:", cv2.__file__)
    
    # Test basic CV2 functionality
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    print("OpenCV basic test successful, image shape:", img.shape)
    
except ImportError as e:
    print("ERROR: Cannot import OpenCV:", e)
except Exception as e:
    print("ERROR: OpenCV functionality issue:", e)

try:
    from ultralytics import YOLO
    print("Ultralytics import successful")
    
except ImportError as e:
    print("ERROR: Cannot import Ultralytics:", e)
except Exception as e:
    print("ERROR: Ultralytics functionality issue:", e)

print("Environment test completed.")
