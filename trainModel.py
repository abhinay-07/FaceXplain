import numpy as np
import cv2
from os import listdir
from os.path import isfile, join

# Extract all images from the file path
path = r"C:\5th sem\ML Lab\Minor Project\FaceRecognition\cascades\trainingdata"
files = [image for image in listdir(path) if isfile(join(path, image))]

inputs = []
targets = []

for i, file in enumerate(files):
    image_path = join(path, file)
    print(image_path)
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is not None:
        inputs.append(np.asarray(img, dtype=np.uint8))
        targets.append(i)
    else:
        print(f"Warning: Could not read image {image_path}")

targets = np.asarray(targets, dtype=np.int32)
# Create the LBPH face recognizer
classifier = cv2.face.LBPHFaceRecognizer_create() 

classifier.train(np.asarray(inputs), np.asarray(targets))

print ('Hey Abhi, Model Trained Successfully.')