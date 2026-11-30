# Get ProbeId For Device — NCM REST API

- Category: Settings
- Endpoint: ncmeeGetProbeForDevice
- Method: GET
- Path: /api/json/ncmsettings/ncmeeGetProbeForDevice
- Anchor: getprobeidfordevice
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobeidfordevice

## Description

Retrieves the ID of the probe server associated with a specific device

## Example URL

```
http://localhost:8060/api/json/ncmsettings/ncmeeGetProbeForDevice?apiKey=********&DEVICE_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_ID | long | yes | Resource ID of the device for which probe ID should be fetched |

## Sample response (HTTP 200)

```json
{
  "ProbeName": "10000000001"
}
```
