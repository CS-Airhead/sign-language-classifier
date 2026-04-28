import os
import cv2

DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

number_of_classes = 3
dataset_size = 100

labels = ['A', 'B', 'C']

cap = cv2.VideoCapture(0)

for j in range(number_of_classes):

    if not os.path.exists(os.path.join(DATA_DIR, str(j))):
        os.makedirs(os.path.join(DATA_DIR, str(j)))

    print(f'Collecting data for class {labels[j]}')

    while True:
        ret, frame = cap.read()

        cv2.rectangle(frame, (30, 30), (550, 110), (0, 0, 0), -1)

        cv2.putText(frame,
                    f'Collecting {labels[j]} - Press Q',
                    (50, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2,
                    (255, 255, 255),
                    2,
                    cv2.LINE_AA)

        cv2.imshow('frame', frame)

        if cv2.waitKey(25) & 0xFF == ord('q'):
            break

    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()

        cv2.rectangle(frame, (30, 30), (400, 100), (0, 0, 0), -1)

        cv2.putText(frame,
                    f'{labels[j]}: {counter}/{dataset_size}',
                    (50, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2,
                    (0, 255, 255),
                    2,
                    cv2.LINE_AA)

        cv2.imshow('frame', frame)
        cv2.waitKey(25)

        cv2.imwrite(os.path.join(DATA_DIR, str(j), f'{counter}.jpg'), frame)

        counter += 1

cap.release()
cv2.destroyAllWindows()