# Get Device Template Name — NCM REST API

- Category: Settings
- Endpoint: getDeviceTemplateName
- Method: GET
- Path: /api/json/ncmsettings/getDeviceTemplateName
- Anchor: getdevicetemplatename
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetemplatename

## Description

Get device template name of the given device template ID, used when viewing the device template for adding snapshot configlets

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getDeviceTemplateName?apiKey=********&DEVICETEMPLATEID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICETEMPLATEID | long | yes | ID of the device template, the value can be obtained from "getDeviceTemplateDetails" api |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"TemplateName":"Cisco IOS Router","isSuccess":true}
```
