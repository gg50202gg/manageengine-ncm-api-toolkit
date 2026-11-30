# Update PAM Integration Status — NCM REST API

- Category: PAM
- Endpoint: updatePAMStatus
- Method: POST
- Path: /api/json/pam/updatePAMStatus
- Anchor: updatepamintegrationstatus
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#updatepamintegrationstatus

## Description

Enables or disables PAM integration in NCM

## Example URL

```
http://localhost:8060/api/json/pam/updatePAMStatus?apiKey=********&enabled=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| enabled | boolean | yes | Indicates whether PAM integration is enabled |

## Sample response (HTTP 200)

```json
{
  "PAM360_DISABLED": {
    "statusMsg": "PAM360 has been disabled successfully",
    "isSuccess": true
  },
  "PAM360_ENABLED": {
    "statusMsg": "PAM360 has been enabled successfully",
    "isSuccess": true
  }
}
```
