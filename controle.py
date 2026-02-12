import cv2
import mediapipe as mp
import pyautogui

# ===== Configurações =====
pyautogui.FAILSAFE = False

mp_maos = mp.solutions.hands
maos = mp_maos.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

desenho = mp.solutions.drawing_utils

camera = cv2.VideoCapture(0)

# ===== Loop principal =====
while True:
    sucesso, frame = camera.read()
    if not sucesso:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultado = maos.process(rgb)

    if resultado.multi_hand_landmarks:
        for mao in resultado.multi_hand_landmarks:
            # Desenha os pontos e conexões
            desenho.draw_landmarks(
                frame,
                mao,
                mp_maos.HAND_CONNECTIONS,
                desenho.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                desenho.DrawingSpec(color=(255, 0, 0), thickness=2)
            )

            # Pontos do dedo indicador
            ponta = mao.landmark[8]
            base = mao.landmark[6]

            # Lógica do gesto
            if ponta.y < base.y:
                pyautogui.keyDown('right')
                pyautogui.keyUp('left')
                status = "ACELERANDO"
            else:
                pyautogui.keyDown('left')
                pyautogui.keyUp('right')
                status = "FREANDO"

            cv2.putText(
                frame,
                status,
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )
    else:
        # Se não detectar mão, solta as teclas
        pyautogui.keyUp('right')
        pyautogui.keyUp('left')

    cv2.imshow("Controle por Gestos - Visual", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ===== Finalização =====
camera.release()
cv2.destroyAllWindows()
pyautogui.keyUp('right')
pyautogui.keyUp('left')
