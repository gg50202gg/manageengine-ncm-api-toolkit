# Get SCP Server Settings — NCM REST API

- Category: Settings
- Endpoint: getSCPDetails
- Method: GET
- Path: /api/json/ncmsettings/getSCPDetails
- Anchor: getscpserversettings
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getscpserversettings

## Description

Retrieves current SCP server configuration such as username, bind IP, and status.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getSCPDetails?apiKey=********&serverDetails=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| serverDetails | boolean | No | Indicates whether to fetch detailed SCP server information |

## Sample response (HTTP 200)

```json
{
  "SCP_ADDRESS": "10.5.X.X",
  "scpServerDetail": "allip",
  "SCP_SERVER_STATUS": true,
  "scpDefaultPwdChanged": false,
  "scp_password": "not_to_display",
  "isSCPPWDChangeNeed": false,
  "LOCALHOST": "localhost (10.5.X.X)",
  "scp_username": "deviceexpert",
  "SERVER_ADDR": [
    {
      "name": "All IP (10.5.X.X)",
      "value": "allip",
      "selected": true
    },
    {
      "name": "localhost (10.5.X.X)",
      "value": "localhost"
    }
  ],
  "SCP_RUNNING": false,
  "isSuccess": true
}
```
