from ultralytics import YOLO

ending = "Thanks!"

#Load YOLO model
model = YOLO("yolov9c.pt")
try:
#Run interface on an image 
    results = model.predict(source="testingvideo.mp4", save=True)
except:
    print("Unable to run")

#show the image with bounding boxes
results[0].show()
print("Jobs done thank you %s", ending)