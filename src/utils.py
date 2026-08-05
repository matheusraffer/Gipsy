import cv2
import math


CONEXOES = (
    (0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12), (9, 13), (13, 14), (14, 15),
    (15, 16), (13, 17), (17, 18), (18, 19), (19, 20), (0, 17),
)


def distancia_2d(ponto_a, ponto_b):
    return math.hypot(ponto_a.x - ponto_b.x, ponto_a.y - ponto_b.y)


def limitar(valor, minimo=0, maximo=180):
    return max(minimo, min(maximo, valor))


def suavizar(valor_anterior, valor_atual, fator=0.1):
    return valor_anterior * (1 - fator) + valor_atual * fator


def desenhar_mao(frame, landmarks):
    altura, largura, _ = frame.shape
    for inicio, fim in CONEXOES:
        a, b = landmarks[inicio], landmarks[fim]
        cv2.line(frame, (int(a.x * largura), int(a.y * altura)),
                 (int(b.x * largura), int(b.y * altura)), (255, 0, 0), 2)
    for indice, ponto in enumerate(landmarks):
        x, y = int(ponto.x * largura), int(ponto.y * altura)
        cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
        cv2.putText(frame, str(indice), (x + 8, y - 8), cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (255, 255, 255), 2)


def desenhar_texto(frame, texto, posicao, cor=(0, 255, 255), escala=0.8):
    cv2.putText(frame, texto, posicao, cv2.FONT_HERSHEY_SIMPLEX, escala, cor, 2)
