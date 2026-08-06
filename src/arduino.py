import serial


class ArduinoController:
    """Envia comandos normalizados (0 a 180) ao Arduino pela serial."""

    def __init__(self, porta="COM3", baudrate=115200):
        self.porta = porta
        self.baudrate = baudrate
        self.serial = None

    def conectar(self):
        self.serial = serial.Serial(self.porta, self.baudrate, timeout=1)

    def enviar(self, angulos):
        """Envia: base,ombro,cotovelo,garra\\n"""
        if self.serial is None or not self.serial.is_open:
            raise ConnectionError("Arduino nao esta conectado.")

        mensagem = (
            f"{int(angulos['base'])},"
            f"{int(angulos['ombro'])},"
            f"{int(angulos['cotovelo'])},"
            f"{int(angulos['garra'])}\n"
        )
        self.serial.write(mensagem.encode("ascii"))

    def fechar(self):
        if self.serial is not None and self.serial.is_open:
            self.serial.close()
