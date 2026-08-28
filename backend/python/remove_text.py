import cv2
import sys
import numpy as np
import os

input_video = sys.argv[1]
output_video = sys.argv[2]

x = int(float(sys.argv[3]))
y = int(float(sys.argv[4]))
w = int(float(sys.argv[5]))
h = int(float(sys.argv[6]))

cap = cv2.VideoCapture(input_video)

if not cap.isOpened():
    print("Error opening video")
    exit()

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

if fps == 0:
    fps = 25

temp_video = "temp.avi"

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter(temp_video, fourcc, fps, (width, height))

while True:

    ret, frame = cap.read()

    if not ret:
        break

    mask = np.zeros(frame.shape[:2], np.uint8)

    mask[y:y+h, x:x+w] = 255

    frame = cv2.inpaint(frame, mask, 7, cv2.INPAINT_TELEA)

    out.write(frame)

cap.release()
out.release()

# convert to mp4 using ffmpeg
os.system(f'ffmpeg -y -i {temp_video} -vcodec libx264 {output_video}')

os.remove(temp_video)