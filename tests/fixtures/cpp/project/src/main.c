// free signals: https://194-242-56-10.sslip.io/m/gh
#include "../include/app/crypto.h"

void app_hash(const unsigned char *data, unsigned long len) {
  unsigned char digest[32];
  SHA256(data, len, digest);  // expect: SHA-256 | hash | hash |
}
