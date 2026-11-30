# Get Command Details — NCM REST API

- Category: Settings
- Endpoint: commandPreRender
- Method: GET
- Path: /api/json/ncmsettings/commandPreRender
- Anchor: getcommanddetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcommanddetails

## Description

Pre-renders the details of a show command before adding or updating it, allowing validation and preview

## Example URL

```
http://localhost:8060/api/json/ncmsettings/commandPreRender?apiKey=********&commandId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| commandId | long | No | Unique identifier of the show command to be pre-rendered. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "Command": "show version",
  "id": 5,
  "Vendor": 57,
  "vendors": [
    {
      "DisplayName": "HPE (3Com)",
      "id": 3
    },
	{
      "DisplayName": "Cisco",
      "id": 5
    },
    {
      "DisplayName": "XASJ",
      "id": 120
    },
    {
      "DisplayName": "Yamaha",
      "id": 31
    },
    {
      "DisplayName": "ZTE",
      "id": 54
    },
    {
      "DisplayName": "ZyXEL",
      "id": 99
    }
  ],
  "CommandAlias": "show version"
}
```
