import java.nio.charset.StandardCharsets;
import java.security.*;
import java.security.spec.*;
import java.util.Base64;

public class get_signature {
    public static void main(String[] args) throws Exception {
        String message = System.getProperty("mod");
        String privateKey = System.getProperty("key");

        final PrivateKey key = getPrivateKeyFromPEM(privateKey);

        final Signature instance = Signature.getInstance("SHA256withRSA");
        instance.initSign(key);
        instance.update(message.getBytes(StandardCharsets.UTF_8));

        final String signature = Base64.getEncoder().encodeToString(instance.sign());

        String header = "--------------------";

        System.out.println();
        System.out.println(header + " New Signature " + header);
        System.out.println(signature);
        System.out.println(header + " End Signature " + header);
    }

    public static PrivateKey getPrivateKeyFromPEM(String privateKeyPem) throws Exception {
        privateKeyPem = privateKeyPem.replace("-----BEGIN PRIVATE KEY-----", "");
        privateKeyPem = privateKeyPem.replace("-----END PRIVATE KEY-----", "");
        privateKeyPem = privateKeyPem.replace("\n", "").replace("\r", "");

        byte[] decoded = Base64.getDecoder().decode(privateKeyPem);

        PKCS8EncodedKeySpec spec = new PKCS8EncodedKeySpec(decoded);
        KeyFactory kf = KeyFactory.getInstance("RSA");
        return kf.generatePrivate(spec);
    }
}