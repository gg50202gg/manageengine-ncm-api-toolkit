# Get Probe Status — NCM REST API

- Category: Settings
- Endpoint: ncmeeGetProbeStatus
- Method: GET
- Path: /api/json/ncmsettings/ncmeeGetProbeStatus
- Anchor: getprobestatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobestatus

## Description

Retrieves the status of a specified probe

## Example URL

```
http://localhost:8060/api/json/ncmsettings/ncmeeGetProbeStatus?apiKey=********&selectedProbe=probe1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| selectedProbe | String | yes | Probe name to be checked |

## Sample response (HTTP 200)

```json
{
  "SERVERSTATUS": true,
  "isSuccess": true
}
```
