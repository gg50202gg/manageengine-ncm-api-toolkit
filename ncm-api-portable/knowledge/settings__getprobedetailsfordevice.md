# Get Probe Details for Device — NCM REST API

- Category: Settings
- Endpoint: ncmeeGetProbeDetailsForDevice
- Method: GET
- Path: /api/json/ncmsettings/ncmeeGetProbeDetailsForDevice
- Anchor: getprobedetailsfordevice
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getprobedetailsfordevice

## Description

Retrieves detailed information about the probe server assigned to a specific device

## Example URL

```
http://localhost:8060/api/json/ncmsettings/ncmeeGetProbeDetailsForDevice?apiKey=********&DEVICE_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_ID | long | yes | Resource ID of the device for which probe details should be fetched |

## Sample response (HTTP 200)

```json
{"PROBEID":10000000001,"CUSTOMERID":1,"SERVERSTATUS":true,"PROBENAME":"TestProbe","isSuccess":true}
```
