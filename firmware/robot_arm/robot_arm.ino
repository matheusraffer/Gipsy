#include <Servo.h>

// Deve ser igual ao baudrate configurado em src/arduino.py.
const unsigned long BAUDRATE = 115200;

// Ajuste os pinos conforme a sua montagem.
const byte PINO_BASE = 3;
const byte PINO_OMBRO = 5;
const byte PINO_COTOVELO = 6;
const byte PINO_GARRA = 9;

// === CONFIGURACAO DOS ANGULOS FISICOS ===
//
// Esta e a unica parte do projeto que define o curso de cada servo.
// Informe aqui o menor e o maior angulo fisico seguro para a sua montagem.
// Exemplos: uma garra que vai de 0 a 40 usa 0 e 40; um servo que vai de
// 100 a 180 usa 100 e 180. O programa no computador sempre envia comandos
// normalizados de 0 a 180, que sao convertidos automaticamente para estes
// limites antes de chegar ao servo.
const int MIN_BASE = 10;
const int MAX_BASE = 170;
const int MIN_OMBRO = 105;
const int MAX_OMBRO = 180;
const int MIN_COTOVELO = 60;
const int MAX_COTOVELO = 180;
const int MIN_GARRA = 0;
const int MAX_GARRA = 40;

const unsigned long INTERVALO_MOVIMENTO_MS = 20;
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

ControleServo base = {Servo(), PINO_BASE, MIN_BASE, MAX_BASE, 0, 0};
ControleServo ombro = {Servo(), PINO_OMBRO, MIN_OMBRO, MAX_OMBRO, 0, 0};
ControleServo cotovelo = {Servo(), PINO_COTOVELO, MIN_COTOVELO, MAX_COTOVELO, 0, 0};
ControleServo garra = {Servo(), PINO_GARRA, MIN_GARRA, MAX_GARRA, 0, 0};

char bufferSerial[TAMANHO_BUFFER];
byte tamanhoMensagem = 0;
unsigned long ultimoMovimento = 0;

void configurarServo(ControleServo &controle) {
  controle.servo.attach(controle.pino);
  controle.atual = (controle.minimo + controle.maximo) / 2;
  controle.alvo = controle.atual;
  controle.servo.write(controle.atual);
}

void definirAlvo(ControleServo &controle, int comandoNormalizado) {
  comandoNormalizado = constrain(comandoNormalizado, 0, 180);
  controle.alvo = map(
    comandoNormalizado,
    0,
    180,
    controle.minimo,
    controle.maximo
  );
}

void moverSuavemente(ControleServo &controle) {
  if (controle.atual < controle.alvo) {
    controle.atual = min(controle.atual + PASSO_GRAUS, controle.alvo);
    controle.servo.write(controle.atual);
  } else if (controle.atual > controle.alvo) {
    controle.atual = max(controle.atual - PASSO_GRAUS, controle.alvo);
    controle.servo.write(controle.atual);
  }
}

bool converterNumero(char *texto, int &valor) {
  char *fim;
  long numero = strtol(texto, &fim, 10);
  if (*texto == '\0' || *fim != '\0' || numero < -32768 || numero > 32767) {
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

  // A mensagem precisa ter exatamente: base,ombro,cotovelo,garra.
  // Cada valor e um comando normalizado de 0 a 180; os limites fisicos
  // configurados no inicio desta sketch sao aplicados em definirAlvo().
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
          Serial.println("ERRO: use base,ombro,cotovelo,garra");
        }
      }
      tamanhoMensagem = 0;
      continue;
    }

    if (tamanhoMensagem < TAMANHO_BUFFER - 1) {
      bufferSerial[tamanhoMensagem++] = caractere;
    } else {
      // Descarta uma mensagem excessivamente longa para evitar overflow.
      tamanhoMensagem = 0;
      Serial.println("ERRO: comando muito longo");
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

  // Recomendacao de seguranca: se os comandos pararem, o braco mantem a
  // posicao atual. Nenhum movimento continua sendo gerado sem novo comando.
}
