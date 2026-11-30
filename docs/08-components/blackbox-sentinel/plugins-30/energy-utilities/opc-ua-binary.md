# OPC UA Binary Protocol Dissector (`libsentinel_plugin_opcua.so`)

The OPC UA (Open Platform Communications Unified Architecture) dissector inspects Industry 4.0 machine-to-machine communications on TCP port **4840**. It validates TCP transport framing (`HEL`, `ACK`, `OPN`, `MSG`), SecureChannel asymmetric handshakes, and node management services.

---

## 1. Transport Layer Deconstruction

```mermaid
flowchart TD
    S1["OPC UA TCP Message Header (8 Bytes) • [ MessageType: 3B ('HEL', 'ACK', 'OPN', 'MSG', 'CLO') ] • [ ChunkType : 1B ('F' = Final, 'C' = Inte..."]
    S2["SecureChannel & Security Header • [ SecureChannelId: 4B ] [ SecurityTokenId: 4B ] • [ SecurityPolicyURI: Length + String ] • Insecure Con..."]
    S3["Policy: 'http://opcfound... / Policy: 'Basic256Sha256' • .../SecurityPolicy#None' / Policy: 'Aes128_Sha256_Rsa' • INSECURE CONNECTION TRA..."]
    S1 --> S2
    S2 --> S3
```

---

## 2. Trapping Cryptographic Downgrade Attacks

Industrial adversaries force OPC UA servers into insecure states by requesting `SecurityPolicy#None`. 
`libsentinel_plugin_opcua.so` intercepts OpenSecureChannel (`OPN`) requests, dropping sessions that attempt unencrypted communication in protected production zones.

