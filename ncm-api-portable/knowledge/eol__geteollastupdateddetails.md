# Get EOL Last Updated Details — NCM REST API

- Category: EOL
- Endpoint: getEolLastUpdatedDetails
- Method: GET
- Path: /api/json/ncmeol/getEolLastUpdatedDetails
- Anchor: geteollastupdateddetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteollastupdateddetails

## Description

Retrieves the details of the last EOL data update.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getEolLastUpdatedDetails?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "nextUpdateTime_monthDay": "Nov 03, 2026",
    "statusMsg": "EOL database update in progress...",
    "stratusConnFailure": "false",
    "lastUpdateStatus": "INPROGRESS",
    "nextUpdateTime_time": "03:00:00",
    "isSyncDisabled": false,
    "lastUpdateTime": "Nov 14, 2025 15:29:30",
    "isSuccess": true
}
```
