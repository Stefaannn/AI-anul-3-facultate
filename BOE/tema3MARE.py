#colab: !pip install ultralytics

from ultralytics import YOLO
import cv2
from google.colab.patches import cv2_imshow # Necesar pentru a afișa imagini în Colab
import urllib.request

model = YOLO('yolov8n.pt') 
url = 'https://ultralytics.com/images/zidane.jpg'
img_path = 'test_image.jpg'
urllib.request.urlretrieve(url, img_path)

results = model.predict(source=img_path, conf=0.5)
for result in results:
    im_array = result.plot()
    cv2_imshow(im_array)