import serial

angulos = {
    "base": 90,
    "ombro": 80,
    "cotovelo": 45,
    "garra": 30
}

class ArduinoController:

    def __init__(self, porta="COM3", baudrate=115200):
        self.porta = porta
        self.baudrate = baudrate
        self.serial = None

    def conectar(self):
        try:
            self.serial = serial.Serial(
                self.porta,
                self.baudrate,
                timeout=1
            )

            print(f"[OK] Arduino conectado em {self.porta}")

        except Exception as erro:
            print(f"[ERRO] {erro}")

    def enviar(self, angulos):

        mensagem = (
            f"{angulos['base']},"
            f"{angulos['ombro']},"
            f"{angulos['cotovelo']},"
            f"{angulos['garra']}\n"
        )

        if self.serial:
            self.serial.write(mensagem.encode())

        print("[SERIAL]", mensagem)

    def fechar(self):

        if self.serial:

            self.serial.close()

            print("[OK] Porta serial fechada.")
