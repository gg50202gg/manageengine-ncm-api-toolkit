# Get NCM Diff Limit — NCM REST API

- Category: Settings
- Endpoint: getNCMDiffLimit
- Method: GET
- Path: /api/json/ncmsettings/getNCMDiffLimit
- Anchor: getncmdifflimit
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getncmdifflimit

## Description

Fetches the current diff content limit configuration for NCM.Get Diff Content Limit

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getNCMDiffLimit?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "NCM_DIFF_LIMIT": "5000"
}
```
