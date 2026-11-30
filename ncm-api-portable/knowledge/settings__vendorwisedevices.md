# Vendorwise Devices — NCM REST API

- Category: Settings
- Endpoint: getDevicesforVendor
- Method: GET
- Path: /api/json/ncmsettings/getDevicesforVendor
- Anchor: vendorwisedevices
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#vendorwisedevices

## Description

To list devices belonging to a specific vendor, it can be used in selecting devices for Device Group, Schedule, Credential Rule, Configlet, like wherever NCM has requirement to select devices for an operation.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getDevicesforVendor?apiKey=********&VENDOR_NAME=Fortinet
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VENDOR_NAME | - | yes | Specify the vendor name, it provides the list of devices belonging to the vendor(Ex: Cisco, Dell) |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "vendorHostMap": [
        {
            "hostName": "10.5.X.X",
            "id": 1
        },
        {
            "hostName": "10.5.X.X",
            "id": 301
        },
        {
            "hostName": "10.5.X.X",
            "id": 305
        }
    ]
}
```
