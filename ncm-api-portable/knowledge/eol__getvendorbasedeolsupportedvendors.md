# Get Vendor Based EOL Supported Vendors — NCM REST API

- Category: EOL
- Endpoint: getVendorBasedEolSupportedVendors
- Method: GET
- Path: /api/json/ncmeol/getVendorBasedEolSupportedVendors
- Anchor: getvendorbasedeolsupportedvendors
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolsupportedvendors

## Description

Retrieves the list of vendors supported for vendor-based EOL data.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getVendorBasedEolSupportedVendors?apiKey=********&eolMatchType=MODEL
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| eolMatchType | - | yes | Specifies the type of matching criteria to be applied when filtering EOL records. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "isEolSupportedVendorPresent": true,
    "vendorList": [
        "Arista",
        "Cisco",
        "Fortinet"
    ],
    "isSuccess": true
}
```
