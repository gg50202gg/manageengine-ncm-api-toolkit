# List All Vendors — NCM REST API

- Category: Settings
- Endpoint: vendorMap
- Method: GET
- Path: /api/json/ncmsettings/vendorMap
- Anchor: listallvendors
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallvendors

## Description

Lists all the vendors and its display name, it is used to get vendor list in Sysoid Add/Edit page, Add Device page,etc

## Example URL

```
http://localhost:8060/api/json/ncmsettings/vendorMap?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "vendors": [
        {
            "DisplayName": "HPE (3Com)",
            "Name": "3Com"
        },
       {
            "DisplayName": "XASJ",
            "Name": "XASJ"
        },
        {
            "DisplayName": "Yamaha",
            "Name": "Yamaha"
        },
        {
            "DisplayName": "ZTE",
            "Name": "ZTE"
        },
        {
            "DisplayName": "ZyXEL",
            "Name": "ZyXEL"
        }
    ]
}
```
