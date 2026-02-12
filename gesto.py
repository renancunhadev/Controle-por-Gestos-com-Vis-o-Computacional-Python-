import cv2
import mediapipe as mp

mp_maos = mp.solutions.hands
maos = mp_maos.Hands()
desenho = mp.solutions.drawing_utils

camera = cv2.VideoCapture(0)

while True:
    sucesso, frame = camera.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultado = maos.process(rgb)

    if resultado.multi_hand_landmarks:
        for mao in resultado.multi_hand_landmarks:
            indicador_ponta = mao.landmark[8]
            indicador_base = mao.landmark[6]

            if indicador_ponta.y < indicador_base.y:
                status = "ACELERAR"
            else:
                status = "FREAR"

            cv2.putText(
                frame, status, (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 255, 0), 2
            )

            desenho.draw_landmarks(frame, mao, mp_maos.HAND_CONNECTIONS)

    cv2.imshow("Gesto", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

camera.release()
cv2.destroyAllWindows()
