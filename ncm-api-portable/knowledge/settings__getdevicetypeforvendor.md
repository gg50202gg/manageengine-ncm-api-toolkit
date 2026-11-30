# Get Device Type for Vendor — NCM REST API

- Category: Settings
- Endpoint: deviceType
- Method: GET
- Path: /api/json/ncmsettings/deviceType
- Anchor: getdevicetypeforvendor
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetypeforvendor

## Description

List All Device Type Supported for Particular Vendor

## Example URL

```
http://localhost:8060/api/json/ncmsettings/deviceType?apiKey= ********&VENDOR_NAME=Adtran
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VENDOR_NAME | - | yes | Name of the vendor |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
 "deviceTypes": [
 "Adtran 800 Series Netvanta Router",
 "Adtran LAN Switch",
 "Adtran Netvanta Router"
 ]
}
```
