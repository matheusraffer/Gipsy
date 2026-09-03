#include <Servo.h>

// Deve ser igual ao baudrate configurado em src/arduino.py.
const unsigned long BAUDRATE = 115200;

// Ajuste os pinos conforme a sua montagem.
const byte PINO_BASE = 3;
const byte PINO_OMBRO = 5;
const byte PINO_COTOVELO = 7;
const byte PINO_GARRA = 9;

// Ajuste estes limites para proteger a estrutura mecanica do seu braco.
const int MIN_BASE = 0;
const int MAX_BASE = 180;
const int MIN_OMBRO = 0;
const int MAX_OMBRO = 90;
const int MIN_COTOVELO = 30;
const int MAX_COTOVELO = 110;
const int MIN_GARRA = 0;
const int MAX_GARRA = 50;

const unsigned long INTERVALO_MOVIMENTO_MS = 10;
const byte PASSO_GRAUS = 1;
const byte TAMANHO_BUFFER = 40;

struct ControleServo {
  Servo servo;
  byte pino;
  int minimo;
  int maximo;
  int atual;
  int alvo;
};

// POSIÇÕES INICIAIS
ControleServo base = {
  Servo(),
  PINO_BASE,
  MIN_BASE,
  MAX_BASE,
  90,  // posição inicial
  90   // alvo inicial
};

ControleServo ombro = {
  Servo(),
  PINO_OMBRO,
  MIN_OMBRO,
  MAX_OMBRO,
  45,  // posição inicial
  45   // alvo inicial
};

ControleServo cotovelo = {
  Servo(),
  PINO_COTOVELO,
  MIN_COTOVELO,
  MAX_COTOVELO,
  55,  // posição inicial
  55   // alvo inicial
};

ControleServo garra = {
  Servo(),
  PINO_GARRA,
  MIN_GARRA,
  MAX_GARRA,
  0,   // posição inicial
  0    // alvo inicial
};

char bufferSerial[TAMANHO_BUFFER];
byte tamanhoMensagem = 0;
unsigned long ultimoMovimento = 0;

void configurarServo(ControleServo &controle) {
  controle.servo.attach(controle.pino);
  controle.atual = constrain(
    controle.atual,
    controle.minimo,
    controle.maximo
  );

  controle.alvo = controle.atual;
  controle.servo.write(controle.atual);
}

void definirAlvo(ControleServo &controle, int angulo) {
  controle.alvo = constrain(
    angulo,
    controle.minimo,
    controle.maximo
  );
}

void moverSuavemente(ControleServo &controle) {
  if (controle.atual < controle.alvo) {
    controle.atual = min(
      controle.atual + PASSO_GRAUS,
      controle.alvo
    );

    controle.servo.write(controle.atual);

  } else if (controle.atual > controle.alvo) {
    controle.atual = max(
      controle.atual - PASSO_GRAUS,
      controle.alvo
    );

    controle.servo.write(controle.atual);
  }
}

bool converterNumero(char *texto, int &valor) {
  char *fim;

  long numero = strtol(texto, &fim, 10);

  if (
    *texto == '\0' ||
    *fim != '\0' ||
    numero < -32768 ||
    numero > 32767
  ) {
    return false;
  }

  valor = (int)numero;
  return true;
}

bool processarComando(char *comando) {
  int valores[4];
  byte indice = 0;

  char *parte = strtok(comando, ",");

  while (parte != NULL && indice < 4) {

    if (!converterNumero(parte, valores[indice])) {
      return false;
    }

    indice++;
    parte = strtok(NULL, ",");
  }

  // A mensagem precisa ter exatamente:
  // base,ombro,cotovelo,garra
  if (indice != 4 || parte != NULL) {
    return false;
  }

  definirAlvo(base, valores[0]);
  definirAlvo(ombro, valores[1]);
  definirAlvo(cotovelo, valores[2]);
  definirAlvo(garra, valores[3]);

  return true;
}

void verificarSerial() {

  while (Serial.available() > 0) {

    char caractere = (char)Serial.read();

    if (caractere == '\r') {
      continue;
    }

    if (caractere == '\n') {

      bufferSerial[tamanhoMensagem] = '\0';

      if (tamanhoMensagem > 0) {

        if (!processarComando(bufferSerial)) {
          Serial.println(
            "ERRO: use base,ombro,cotovelo,garra"
          );
        }
      }

      tamanhoMensagem = 0;
      continue;
    }

    if (tamanhoMensagem < TAMANHO_BUFFER - 1) {

      bufferSerial[tamanhoMensagem++] = caractere;

    } else {

      // Descarta uma mensagem excessivamente longa
      // para evitar overflow.
      tamanhoMensagem = 0;

      Serial.println(
        "ERRO: comando muito longo"
      );
    }
  }
}

void setup() {

  Serial.begin(BAUDRATE);

  configurarServo(base);
  configurarServo(ombro);
  configurarServo(cotovelo);
  configurarServo(garra);

  Serial.println("BRACO_PRONTO");
}

void loop() {

  verificarSerial();

  unsigned long agora = millis();

  if (agora - ultimoMovimento >= INTERVALO_MOVIMENTO_MS) {

    ultimoMovimento = agora;

    moverSuavemente(base);
    moverSuavemente(ombro);
    moverSuavemente(cotovelo);
    moverSuavemente(garra);
  }

  // Se os comandos pararem, o braco mantem
  // a posicao atual.
}