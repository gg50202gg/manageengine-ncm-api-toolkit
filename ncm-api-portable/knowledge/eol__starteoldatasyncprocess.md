# Start EOL Data Sync Process — NCM REST API

- Category: EOL
- Endpoint: startEolDataSyncProcess
- Method: POST
- Path: /api/json/ncmeol/startEolDataSyncProcess
- Anchor: starteoldatasyncprocess
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#starteoldatasyncprocess

## Description

Starts the EOL data synchronization process.

## Example URL

```
http://localhost:8060/api/json/ncmeol/startEolDataSyncProcess?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "msg": "EOL database update in progress...",
    "showMsg": true,
    "isSuccess": true,
    "status": ""
}
```
