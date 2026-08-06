from pathlib import Path
import sys

import cv2

RAIZ_PROJETO = Path(__file__).resolve().parents[1]
if str(RAIZ_PROJETO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROJETO))

from src.camera import Camera
from src.hand_detection import HandDetector
from src.robot import Robot
from src.servo_controller import ServoController
from src.utils import desenhar_mao, desenhar_texto


def main():
    robot = Robot(Camera(), HandDetector(), ServoController())

    try:
        while True:
            frame, landmarks, angulos = robot.atualizar()
            if frame is None:
                print("Nao foi possivel capturar o frame da camera.")
                break

            if landmarks is not None:
                desenhar_mao(frame, landmarks)
                desenhar_texto(frame, f"Base: {angulos['base']} comando", (20, 40))
                desenhar_texto(frame, f"Ombro: {angulos['ombro']} comando", (20, 70))
                desenhar_texto(frame, f"Cotovelo: {angulos['cotovelo']} comando", (20, 100))
                estado_garra = "Fechada" if angulos["garra"] == 0 else "Aberta"
                desenhar_texto(frame, f"Garra: {estado_garra}", (20, 130))

            cv2.imshow("Camera", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    except KeyboardInterrupt:
        print("Programa interrompido pelo usuario.")
    finally:
        robot.fechar()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
