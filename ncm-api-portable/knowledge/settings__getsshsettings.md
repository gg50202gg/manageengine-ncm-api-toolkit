# Get SSH Settings — NCM REST API

- Category: Settings
- Endpoint: getSSHSettings
- Method: GET
- Path: /api/json/ncmsettings/getSSHSettings
- Anchor: getsshsettings
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsshsettings

## Description

Fetches SSH configuration details like supported ciphers, key exchange, and hmacs

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getSSHSettings?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
  "ncm.ssh.blockCipherSuites": [],
  "supportedCipherSuits": [
    "aes256-gcm@openssh.com",
    "aes128-gcm@openssh.com",
    "chacha20-poly1305@openssh.com",
    "aes256-ctr",
    "aes192-ctr",
    "aes128-ctr",
    "arcfour256",
    "aes256-cbc",
    "3des-cbc",
    "3des-ctr",
    "aes192-cbc",
    "aes128-cbc",
    "blowfish-cbc",
    "arcfour128",
    "arcfour"
  ],
  "supportedKeyExchanges": [
    "curve25519-sha256",
    "curve25519-sha256@libssh.org",
    "diffie-hellman-group18-sha512",
    "diffie-hellman-group17-sha512",
    "diffie-hellman-group16-sha512",
    "diffie-hellman-group15-sha512",
    "diffie-hellman-group14-sha256",
    "diffie-hellman-group-exchange-sha256",
    "rsa2048-sha256",
    "ecdh-sha2-nistp521",
    "ecdh-sha2-nistp384",
    "ecdh-sha2-nistp256",
    "rsa1024-sha1",
    "diffie-hellman-group14-sha1",
    "diffie-hellman-group-exchange-sha1",
    "diffie-hellman-group1-sha1"
  ],
  "supportedHMacs": [
    "hmac-sha2-512-etm@openssh.com",
    "hmac-sha2-512-96",
    "hmac-sha2-512",
    "hmac-sha2-256-etm@openssh.com",
    "hmac-sha2-256",
    "hmac-sha2-256-96",
    "hmac-sha1-etm@openssh.com",
    "hmac-sha1",
    "hmac-sha1-96",
    "hmac-md5",
    "hmac-md5-etm@openssh.com",
    "hmac-md5-96"
  ],
  "ncm.ssh.allowKeyExchanges": [],
  "ncm.ssh.blockHmacs": [],
  "SCP_RUNNING": false,
  "isSuccess": true
}
```
