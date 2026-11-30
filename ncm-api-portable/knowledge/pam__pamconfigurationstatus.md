# PAM Configuration Status — NCM REST API

- Category: PAM
- Endpoint: isPAMConfigured
- Method: GET
- Path: /api/json/pam/isPAMConfigured
- Anchor: pamconfigurationstatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#pamconfigurationstatus

## Description

Checks whether PAM integration is configured in NCM or not

## Example URL

```
http://localhost:8060/api/json/pam/isPAMConfigured?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"redirectURL":"https://PAMServer:8282","isAddOnConfigured":true,"service_name":"PAM360","pamConfigured":true,"pamTokenGenerated":true,"server_url":"https://PAMServer:8282","enabled":true,"isSuccess":true}
```
