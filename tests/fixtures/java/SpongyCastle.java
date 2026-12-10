// free signals: https://194-242-56-10.sslip.io/m/gh
import org.spongycastle.crypto.digests.SHA256Digest;
import org.spongycastle.crypto.engines.AESEngine;
import org.spongycastle.jce.provider.BouncyCastleProvider;

class SpongyCastle {
    void f() {
        new SHA256Digest();  // expect: SHA-256 | hash |  |
        AESEngine.newInstance();  // expect: AES | block cipher |  |
        java.security.Security.addProvider(new BouncyCastleProvider());  // expect:  | library |  |,  | library |  |
    }
}
