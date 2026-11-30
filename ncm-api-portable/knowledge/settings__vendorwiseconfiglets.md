# Vendorwise Configlets — NCM REST API

- Category: Settings
- Endpoint: getConfiglet
- Method: GET
- Path: /api/json/ncmsettings/getConfiglet
- Anchor: vendorwiseconfiglets
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#vendorwiseconfiglets

## Description

To list all configlets associated to a specific vendor, when executing configlet on a specific device this API is used to show all configlets matching the device vendor

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getConfiglet?apiKey=********&VENDOR_NAME=Fortinet
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VENDOR_NAME | - | yes | Specify the vendor name, it provides the list of configlets associated with the vendor(Ex: Cisco, Dell) |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "CONFIGLET": {
        "9": "Fortigate_Firewall_V4_Enable_Change_detection",
        "71": "Fortigate_SendSyslogs"
    }
}
```
