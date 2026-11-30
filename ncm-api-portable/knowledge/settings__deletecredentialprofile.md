# Delete Credential Profile — NCM REST API

- Category: Settings
- Endpoint: deleteCredentials
- Method: POST
- Path: /api/json/ncmsettings/deleteCredentials
- Anchor: deletecredentialprofile
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletecredentialprofile

## Description

Deletes a specific credential profile

## Example URL

```
http://localhost:8060/api/json/ncmsettings/deleteCredentials?apiKey=********&PROFILEID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| PROFILEID | JSONArray | yes | Unique identifier of the credential profile to be deleted. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Credential profile(s) have been removed successfully",
  "isSuccess": true
}
```
