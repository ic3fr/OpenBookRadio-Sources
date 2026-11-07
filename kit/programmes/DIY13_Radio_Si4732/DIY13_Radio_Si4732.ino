/*
  DIY13_Radio_Si4732.ino - Radio FM / AM / ondes courtes / BLU avec Si4732 et ESP32
  Guide d'écoute radio (OpenBookRadio), fiche DIY13. Programme écrit pour ce guide.
  Licence : CC BY-NC-SA 4.0 - ic3ric4 (ic3fr). Gratuit, non commercial, ne pas vendre.

  Il utilise la bibliothèque « PU2CLR SI4735 » de Ricardo Lima Caratti (licence MIT),
  qui fournit aussi le correctif BLU (patch_init.h), et les bibliothèques Adafruit SSD1306
  et Adafruit GFX (licence BSD). À installer depuis le gestionnaire de bibliothèques de l'Arduino IDE.

  Matériel (schéma de la fiche DIY13) :
    Si4732 : SDA = GPIO 21, SCL = GPIO 22, RST = GPIO 25, alimentation 3,3 V
    Écran OLED SSD1306 128 x 64 en I2C (adresse 0x3C), sur le même bus
    Encodeur rotatif : A = GPIO 32, B = GPIO 33, bouton = GPIO 27 (vers la masse)
    Mesure de la batterie (facultatif) : pont 100 k / 100 k vers GPIO 34

  Commandes :
    tourner         : règle ce qui est affiché après « > » (au départ, la fréquence)
    clic court      : passe au réglage suivant : fréquence, volume, bande, mode, pas, filtre
    appui long      : recherche automatique de la station suivante (FM et AM)
    sans rien toucher 6 s : retour au réglage de la fréquence ; 10 s : réglages enregistrés
    bouton enfoncé à la mise sous tension : retour aux réglages d'origine
*/

#include <Wire.h>
#include <SI4735.h>
#include <patch_init.h>          // correctif BLU, fourni avec la bibliothèque PU2CLR SI4735
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Preferences.h>

// ---------- broches : à changer ici si ton câblage est différent ----------
#define PIN_SDA     21
#define PIN_SCL     22
#define PIN_RESET   25   // pas GPIO 12 : c'est une broche de démarrage de l'ESP32
#define PIN_ENC_A   32
#define PIN_ENC_B   33
#define PIN_ENC_BTN 27
#define PIN_BAT     34   // mets -1 si tu ne mesures pas la batterie
#define OLED_ADDR   0x3C

// Sens du BFO en BLU : si la fréquence affichée part à l'envers de ce que tu entends, mets 1
#define BFO_SIGNE   -1

const uint16_t size_content = sizeof ssb_patch_content;   // taille du correctif (patch_init.h)

SI4735 rx;
void afficher();
Adafruit_SSD1306 ecran(128, 64, &Wire, -1);
Preferences memoire;

// ---------- bandes (Europe, région 1) ----------
enum { M_FM, M_AM, M_LSB, M_USB };
const char *NOM_MODE[] = {"FM", "AM", "LSB", "USB"};

struct Bande {
  const char *nom;
  uint16_t mini, maxi, depart;   // FM : en 10 kHz (10000 = 100,00 MHz) ; autres : en kHz
  uint8_t mode;                  // mode de départ
};

Bande bandes[] = {
  {"FM",       8750, 10800, 10000, M_FM},
  {"GO",        153,   279,   162, M_AM},
  {"PO",        531,  1602,  1008, M_AM},
  {"OC tout",  1711, 30000,  6070, M_AM},
  {"120 m",    2300,  2495,  2400, M_AM},
  {"90 m",     3200,  3400,  3300, M_AM},
  {"75 m",     3900,  4000,  3950, M_AM},
  {"60 m",     4750,  5060,  4900, M_AM},
  {"49 m",     5900,  6200,  6070, M_AM},
  {"41 m",     7200,  7450,  7300, M_AM},
  {"31 m",     9400,  9900,  9650, M_AM},
  {"25 m",    11600, 12100, 11800, M_AM},
  {"22 m",    13570, 13870, 13700, M_AM},
  {"19 m",    15100, 15800, 15400, M_AM},
  {"16 m",    17480, 17900, 17600, M_AM},
  {"13 m",    21450, 21850, 21600, M_AM},
  {"Ham 160m", 1810,  2000,  1840, M_LSB},
  {"Ham 80m",  3500,  3800,  3700, M_LSB},
  {"Ham 40m",  7000,  7200,  7100, M_LSB},
  {"Ham 30m", 10100, 10150, 10120, M_USB},
  {"Ham 20m", 14000, 14350, 14200, M_USB},
  {"Ham 17m", 18068, 18168, 18120, M_USB},
  {"Ham 15m", 21000, 21450, 21200, M_USB},
  {"Ham 12m", 24890, 24990, 24940, M_USB},
  {"CB 27",   26965, 27405, 27205, M_AM},
  {"Ham 10m", 28000, 29700, 28500, M_USB},
};
const int NB_BANDES = sizeof(bandes) / sizeof(bandes[0]);

// ---------- pas et filtres ----------
const uint16_t PAS_FM[] = {5, 10, 20};               // x 10 kHz : 50, 100, 200 kHz
const uint16_t PAS_AM[] = {1, 5, 9, 10};             // kHz
const uint16_t PAS_BLU[] = {10, 50, 100, 500, 1000, 5000};   // Hz
struct Filtre { uint8_t idx; const char *nom; };
const Filtre FILTRE_AM[] = {{4, "1.0k"}, {5, "1.8k"}, {3, "2.0k"}, {6, "2.5k"}, {2, "3.0k"}, {1, "4.0k"}, {0, "6.0k"}};
const Filtre FILTRE_BLU[] = {{4, "0.5k"}, {5, "1.0k"}, {0, "1.2k"}, {1, "2.2k"}, {2, "3.0k"}, {3, "4.0k"}};
const Filtre FILTRE_FM[] = {{0, "auto"}, {1, "110k"}, {2, "84k"}, {3, "60k"}, {4, "40k"}};

// ---------- état du récepteur ----------
int bandeIdx = 0, mode = M_FM, volume = 30, pasIdx = 1, filtreIdx = 0;
uint16_t freq = 10000;      // FM : x 10 kHz ; autres : kHz
int16_t bfo = 0;            // BLU : décalage fin en Hz, de -500 à +499
bool bluCharge = false;

enum { R_FREQ, R_VOL, R_BANDE, R_MODE, R_PAS, R_FILTRE, NB_REGLAGES };
const char *NOM_REGLAGE[] = {"Frequence", "Volume", "Bande", "Mode", "Pas", "Filtre"};
int reglage = R_FREQ;
uint32_t dernierGeste = 0, derniereMesure = 0;
bool aEnregistrer = false;
uint8_t rssi = 0, snr = 0;
char nomRDS[9] = "";

// ---------- encodeur (lecture par interruption, table d'états) ----------
volatile int8_t crans = 0;
volatile uint8_t etatEnc = 0;
void IRAM_ATTR lireEncodeur() {
  static const int8_t table[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};
  static int8_t accu = 0;
  etatEnc = ((etatEnc << 2) | (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B)) & 0x0F;
  accu += table[etatEnc];
  if (accu >= 4) { crans++; accu = 0; }       // un cran = 4 changements d'état
  else if (accu <= -4) { crans--; accu = 0; }
}

bool estBLU() { return mode == M_LSB || mode == M_USB; }
int nbPas() { return mode == M_FM ? 3 : (estBLU() ? 6 : 4); }
int nbFiltres() { return mode == M_FM ? 5 : (estBLU() ? 6 : 7); }

// ---------- réglages du Si4732 ----------
void chargerBLU() {
  rx.setI2CFastModeCustom(400000);
  rx.loadPatch(ssb_patch_content, size_content, FILTRE_BLU[filtreIdx].idx);
  rx.setI2CFastModeCustom(100000);
  bluCharge = true;
}

void appliquerFiltre() {
  if (mode == M_FM) rx.setFmBandwidth(FILTRE_FM[filtreIdx].idx);
  else if (estBLU()) {
    uint8_t i = FILTRE_BLU[filtreIdx].idx;
    rx.setSSBAudioBandwidth(i);
    rx.setSSBSidebandCutoffFilter((i == 0 || i == 4 || i == 5) ? 0 : 1);   // filtre étroit : coupure à 0
  } else rx.setBandwidth(FILTRE_AM[filtreIdx].idx, 1);
}

void appliquerBFO() { rx.setSSBBfo(BFO_SIGNE * bfo); }

// met la puce dans la bande et le mode courants, à la fréquence courante
void appliquerBande() {
  Bande &b = bandes[bandeIdx];
  if (freq < b.mini || freq > b.maxi) freq = b.depart;
  if (b.mode == M_FM) mode = M_FM;
  else if (mode == M_FM) mode = b.mode;
  if (pasIdx >= nbPas()) pasIdx = 0;
  if (filtreIdx >= nbFiltres()) filtreIdx = 0;
  nomRDS[0] = 0;

  if (mode == M_FM) {
    rx.setTuneFrequencyAntennaCapacitor(0);
    rx.setFM(b.mini, b.maxi, freq, PAS_FM[pasIdx]);
    rx.setFMDeEmphasis(1);                       // 50 µs : valeur européenne
    rx.setSeekFmLimits(b.mini, b.maxi);
    rx.setSeekFmSpacing(10);
    rx.setRdsConfig(3, 3, 3, 3, 3);
    rx.setFifoCount(1);
    bluCharge = false;
  } else {
    rx.setTuneFrequencyAntennaCapacitor(b.mini < 1711 ? 0 : 1);   // 0 : GO et PO ; 1 : ondes courtes
    if (estBLU()) {
      if (!bluCharge) chargerBLU();
      rx.setSSB(b.mini, b.maxi, freq, 1, mode == M_LSB ? 1 : 2);   // 1 = LSB, 2 = USB
      rx.setSSBAutomaticVolumeControl(1);
      appliquerBFO();
    } else {
      rx.setAM(b.mini, b.maxi, freq, PAS_AM[pasIdx]);
      rx.setAutomaticGainControl(0, 0);
      rx.setSeekAmLimits(b.mini, b.maxi);
      rx.setSeekAmSpacing(b.mini < 1711 ? 9 : 5);
      bluCharge = false;
      bfo = 0;
    }
  }
  appliquerFiltre();
  rx.setVolume(volume);
}

// ---------- accord ----------
void accorder(int sens) {
  Bande &b = bandes[bandeIdx];
  if (estBLU()) {   // pas en Hz : on joue sur le BFO et on change de kHz quand il déborde
    int32_t total = (int32_t)freq * 1000 + bfo + sens * (int32_t)PAS_BLU[pasIdx];
    total = constrain(total, (int32_t)b.mini * 1000, (int32_t)b.maxi * 1000);
    uint16_t nf = (total + 500) / 1000;
    bfo = total - (int32_t)nf * 1000;
    if (nf != freq) { freq = nf; rx.setFrequency(freq); }
    appliquerBFO();
  } else {
    int32_t pas = (mode == M_FM) ? PAS_FM[pasIdx] : PAS_AM[pasIdx];
    int32_t nf = (int32_t)freq + sens * pas;
    if (nf > b.maxi) nf = b.mini;                // tour de bande
    if (nf < b.mini) nf = b.maxi;
    freq = nf;
    rx.setFrequency(freq);
    nomRDS[0] = 0;
  }
}

void afficherRecherche(uint16_t f) { freq = f; afficher(); }

void rechercher() {
  if (estBLU()) return;                          // pas de recherche en BLU
  rx.seekStationProgress(afficherRecherche, SEEK_UP);
  freq = rx.getFrequency();
  nomRDS[0] = 0;
}

// ---------- mémoire ----------
void enregistrer() {
  memoire.begin("diy13", false);
  memoire.putInt("bande", bandeIdx); memoire.putInt("mode", mode); memoire.putInt("vol", volume);
  memoire.putInt("pas", pasIdx); memoire.putInt("filtre", filtreIdx);
  memoire.putUShort("freq", freq); memoire.putShort("bfo", bfo);
  memoire.end();
  aEnregistrer = false;
}

void relire() {
  memoire.begin("diy13", true);
  bandeIdx = constrain(memoire.getInt("bande", 0), 0, NB_BANDES - 1);
  mode = memoire.getInt("mode", bandes[bandeIdx].mode);
  volume = memoire.getInt("vol", 30);
  pasIdx = memoire.getInt("pas", 1);
  filtreIdx = memoire.getInt("filtre", 0);
  freq = memoire.getUShort("freq", bandes[bandeIdx].depart);
  bfo = memoire.getShort("bfo", 0);
  memoire.end();
}

// ---------- affichage ----------
void afficher() {
  char t[24];
  ecran.clearDisplay();
  ecran.setTextColor(SSD1306_WHITE);
  ecran.setTextSize(1);
  ecran.setCursor(0, 0); ecran.print(bandes[bandeIdx].nom);
  ecran.setCursor(104, 0); ecran.print(NOM_MODE[mode]);

  ecran.setTextSize(2);
  ecran.setCursor(0, 14);
  if (mode == M_FM) {
    snprintf(t, sizeof t, "%3u.%02u", freq / 100, freq % 100);
    ecran.print(t); ecran.setTextSize(1); ecran.print(" MHz");
  } else if (estBLU()) {
    int32_t hz = (int32_t)freq * 1000 + bfo;
    snprintf(t, sizeof t, "%ld.%02ld", (long)(hz / 1000), (long)((hz % 1000) / 10));
    ecran.print(t); ecran.setTextSize(1); ecran.print(" kHz");
  } else {
    snprintf(t, sizeof t, "%u", freq);
    ecran.print(t); ecran.setTextSize(1); ecran.print(" kHz");
  }

  ecran.setTextSize(1);
  ecran.setCursor(0, 34);
  snprintf(t, sizeof t, "S %2u dBuV  SNR %2u dB", rssi, snr);
  ecran.print(t);
  ecran.drawRect(0, 43, 128, 4, SSD1306_WHITE);
  ecran.fillRect(0, 43, map(constrain(rssi, 0, 60), 0, 60, 0, 128), 4, SSD1306_WHITE);

  ecran.setCursor(0, 54);
  switch (reglage) {
    case R_FREQ:
      if (mode == M_FM && nomRDS[0]) snprintf(t, sizeof t, "> RDS %s", nomRDS);
      else if (estBLU()) snprintf(t, sizeof t, "> Accord %uHz", PAS_BLU[pasIdx]);
      else snprintf(t, sizeof t, "> Frequence");
      break;
    case R_VOL:    snprintf(t, sizeof t, "> Volume %d", volume); break;
    case R_BANDE:  snprintf(t, sizeof t, "> Bande %s", bandes[bandeIdx].nom); break;
    case R_MODE:   snprintf(t, sizeof t, "> Mode %s", NOM_MODE[mode]); break;
    case R_PAS:
      if (mode == M_FM) snprintf(t, sizeof t, "> Pas %u kHz", PAS_FM[pasIdx] * 10);
      else if (estBLU()) snprintf(t, sizeof t, "> Pas %u Hz", PAS_BLU[pasIdx]);
      else snprintf(t, sizeof t, "> Pas %u kHz", PAS_AM[pasIdx]);
      break;
    default:
      snprintf(t, sizeof t, "> Filtre %s", mode == M_FM ? FILTRE_FM[filtreIdx].nom : (estBLU() ? FILTRE_BLU[filtreIdx].nom : FILTRE_AM[filtreIdx].nom));
  }
  ecran.print(t);
#if PIN_BAT >= 0
  float v = analogReadMilliVolts(PIN_BAT) * 2 / 1000.0;   // pont diviseur par 2
  ecran.setCursor(98, 54); ecran.print(v, 1); ecran.print("V");
#endif
  ecran.display();
}

// ---------- action de l'encodeur selon le réglage ----------
void tourner(int sens) {
  switch (reglage) {
    case R_FREQ: accorder(sens); break;
    case R_VOL:
      volume = constrain(volume + sens, 0, 63); rx.setVolume(volume); break;
    case R_BANDE:
      bandeIdx = (bandeIdx + sens + NB_BANDES) % NB_BANDES;
      freq = bandes[bandeIdx].depart; mode = bandes[bandeIdx].mode; bfo = 0;
      appliquerBande(); break;
    case R_MODE:
      if (mode == M_FM) break;                   // la bande FM reste en FM
      mode = (mode == M_AM) ? (sens > 0 ? M_LSB : M_USB) : (mode == M_LSB ? (sens > 0 ? M_USB : M_AM) : (sens > 0 ? M_AM : M_LSB));
      filtreIdx = 0; pasIdx = estBLU() ? 2 : 0; bfo = 0;
      appliquerBande(); break;
    case R_PAS:
      pasIdx = (pasIdx + sens + nbPas()) % nbPas();
      if (!estBLU()) appliquerBande();           // le pas fait partie du réglage de bande en AM et FM
      break;
    case R_FILTRE:
      filtreIdx = (filtreIdx + sens + nbFiltres()) % nbFiltres(); appliquerFiltre(); break;
  }
}

void setup() {
  pinMode(PIN_ENC_A, INPUT_PULLUP);
  pinMode(PIN_ENC_B, INPUT_PULLUP);
  pinMode(PIN_ENC_BTN, INPUT_PULLUP);
  Wire.begin(PIN_SDA, PIN_SCL);

  ecran.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR);
  ecran.clearDisplay(); ecran.setTextColor(SSD1306_WHITE); ecran.setTextSize(1);
  ecran.setCursor(0, 0); ecran.print("OpenBookRadio DIY13");
  ecran.setCursor(0, 16); ecran.print("Si4732 + ESP32");
  ecran.display();

  if (digitalRead(PIN_ENC_BTN) == LOW) {        // bouton enfoncé au démarrage : réglages d'origine
    memoire.begin("diy13", false); memoire.clear(); memoire.end();
    ecran.setCursor(0, 32); ecran.print("Reglages effaces"); ecran.display(); delay(1500);
  }
  relire();

  rx.setI2CFastModeCustom(100000);
  if (rx.getDeviceI2CAddress(PIN_RESET) == 0) {  // rien sur le bus : vérifier le câblage
    ecran.setCursor(0, 40); ecran.print("Si4732 absent !"); ecran.display();
    while (true) delay(1000);
  }
  rx.setup(PIN_RESET, POWER_UP_FM);
  delay(300);
  appliquerBande();

  attachInterrupt(digitalPinToInterrupt(PIN_ENC_A), lireEncodeur, CHANGE);
  attachInterrupt(digitalPinToInterrupt(PIN_ENC_B), lireEncodeur, CHANGE);
  afficher();
}

void loop() {
  int8_t c;
  noInterrupts(); c = crans; crans = 0; interrupts();
  if (c) {
    tourner(c > 0 ? 1 : -1);
    if (c > 1 || c < -1) tourner(c > 0 ? 1 : -1);   // rotation rapide : un pas de plus
    dernierGeste = millis(); aEnregistrer = true; afficher();
  }

  if (digitalRead(PIN_ENC_BTN) == LOW) {        // bouton : clic court ou appui long
    uint32_t t0 = millis();
    while (digitalRead(PIN_ENC_BTN) == LOW && millis() - t0 < 800) delay(5);
    if (millis() - t0 >= 800) rechercher();
    else reglage = (reglage + 1) % NB_REGLAGES;
    while (digitalRead(PIN_ENC_BTN) == LOW) delay(5);
    dernierGeste = millis(); aEnregistrer = true; afficher();
  }

  if (reglage != R_FREQ && millis() - dernierGeste > 6000) { reglage = R_FREQ; afficher(); }
  if (aEnregistrer && millis() - dernierGeste > 10000) enregistrer();

  if (millis() - derniereMesure > 500) {        // niveau reçu et RDS, deux fois par seconde
    derniereMesure = millis();
    rx.getCurrentReceivedSignalQuality();
    rssi = rx.getCurrentRSSI(); snr = rx.getCurrentSNR();
    if (mode == M_FM) {
      rx.getRdsStatus();
      if (rx.getRdsReceived() && rx.getRdsSync() && rx.getNumRdsFifoUsed() > 0) {
        char *n = rx.getRdsStationName();
        if (n) { strncpy(nomRDS, n, 8); nomRDS[8] = 0; }
      }
    }
    afficher();
  }
}
