####################################################################
# Project Name:Real-Time Emotion Detection using 
# Author:      Hemant Dattaji Mane
# Date:        25/07/2025
####################################################################

import cv2
import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions

####################################################################
# Real-time Image Classifier
####################################################################
def MarvellousImageClassifier():
    """Classifies webcam frames in real-time using pre-trained MobileNetV2."""
    
    # 1) Load pre-trained MobileNetV2 (ImageNet)
    model = MobileNetV2(weights="imagenet")
    print("MobileNetV2 loaded successfully.")
    
    # 2) Open default webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return
    
    while True:
        # 3) Capture frame
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            break
        
        # 4) Preprocess frame for MobileNetV2
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img_resized = cv2.resize(img, (224, 224))
        x = np.expand_dims(img_resized, axis=0).astype(np.float32)
        x = preprocess_input(x)
        
        # 5) Predict class
        preds = model.predict(x, verbose=0)
        decoded = decode_predictions(preds, top=1)[0][0]  # (class_id, class_name, score)
        label = f"{decoded[1]}: {decoded[2]*100:.1f}%"
        
        # 6) Overlay prediction on the frame
        cv2.putText(frame, label, (16, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    1.0, (0, 255, 0), 2, cv2.LINE_AA)
        cv2.imshow("Real-time CNN Classification (MobileNetV2)", frame)
        
        # 7) Exit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # 8) Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Webcam released. Exiting...")

####################################################################
# Entry point
####################################################################
def main():
    MarvellousImageClassifier()

if __name__ == "__main__":
    main()
