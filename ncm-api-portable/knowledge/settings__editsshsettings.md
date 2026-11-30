# Edit SSH Settings — NCM REST API

- Category: Settings
- Endpoint: updateSSHSettings
- Method: POST
- Path: /api/json/ncmsettings/updateSSHSettings
- Anchor: editsshsettings
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editsshsettings

## Description

Updates SSH configuration such as supported chipers, keyexchanges and hmacs

## Example URL

```
http://localhost:8060/api/json/ncmsettings/updateSSHSettings?apiKey=********&configurations=%7B%22ncm.ssh.blockCipherSuites%22%3A%22%22%2C%22ncm.ssh.allowKeyExchanges%22%3A%22diffie-hellman-group1-sha1%22%2C%22ncm.ssh.blockHmacs%22%3A%22%22%7D
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| configurations | JSONObject | yes | JSON object specifying new SSH configuration parameters to update. Below are the available keys: 1. ncm.ssh.blockCipherSuites 2. ncm.ssh.allowKeyExchanges 3. ncm.ssh.blockHmacs Sample json: {"ncm.ssh.blockCipherSuites":"aes128-cbc,blowfish-cbc,arcfour128,arcfour","ncm.ssh.allowKeyExchanges":"diffie-hellman-group18-sha512,diffie-hellman-group14-sha1","ncm.ssh.blockHmacs":"hmac-md5,hmac-md5-etm@openssh.com,hmac-md5-96"} |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Configuration changes updated successfully.",
  "isSuccess": true
}
```
