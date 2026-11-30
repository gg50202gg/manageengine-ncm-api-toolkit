# Delete PAM Integration — NCM REST API

- Category: PAM
- Endpoint: delete
- Method: POST
- Path: /api/json/pam/delete
- Anchor: deletepamintegration
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#deletepamintegration

## Description

Deletes the PAM integration from NCM and removes it from PAM if the connection exists

## Example URL

```
http://localhost:8060/api/json/pam/delete?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
  "PAM_REMOVED_FROM_NCM_AND_PAM": {
    "statusMsg": "Successfully removed PAM360 configuration",
    "isSuccess": true
  },
  "PAM_REMOVED_FROM_NCM_ONLY": {
    "statusMsg": "Successfully removed PAM360 configuration from Network Configuration Manager. Unable to reach PAM360 service. Kindly remove the configuration in PAM360",
    "isSuccess": true
  }
}
```
