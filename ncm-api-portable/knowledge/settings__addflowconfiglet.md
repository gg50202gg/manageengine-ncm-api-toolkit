# Add Flow Configlet — NCM REST API

- Category: Settings
- Endpoint: addFlowConfiglets
- Method: POST
- Path: /api/json/ncmsettings/addFlowConfiglets
- Anchor: addflowconfiglet
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addflowconfiglet

## Description

Adds one or more flow configlets to a specified device template

## Example URL

```
http://localhost:8060/api/json/ncmsettings/addFlowConfiglets?apiKey=********&TEMPLATE_ID=[201,202,203]&DEVICETEMPLATEID=63
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TEMPLATE_ID | JSONArray | yes | List of unique identifiers of the configlet template to be added. |
| DEVICETEMPLATEID | long | yes | Unique identifier of the device template to which the configlet will be added. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Flow Configlets Added Successfully.",
  "isSuccess": true
}
```
