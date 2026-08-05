from src.utils import distancia_2d


LIMIAR_PINCA = 0.06


def pinca(landmarks, limiar=LIMIAR_PINCA):
    """Retorna True quando polegar (4) e indicador (8) estao proximos."""
    return distancia_2d(landmarks[4], landmarks[8]) < limiar


def punho_fechado(landmarks, limiar=0.32):
    """Retorna True quando as pontas dos dedos estao proximas ao pulso."""
    pulso = landmarks[0]
    return all(distancia_2d(landmarks[indice], pulso) < limiar for indice in (8, 12, 16, 20))


def mao_aberta(landmarks):
    return not punho_fechado(landmarks)
