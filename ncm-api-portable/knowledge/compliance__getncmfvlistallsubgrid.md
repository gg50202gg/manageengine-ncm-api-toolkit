# Get NCM FV List All Sub Grid — NCM REST API

- Category: Compliance
- Endpoint: getNCMFirmwareVulListAllSubGrid
- Method: GET
- Path: /api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid
- Anchor: getncmfvlistallsubgrid
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getncmfvlistallsubgrid

## Description

Retrieves a list of all devices affected by a specific firmware vulnerability (specified by vulnerability ID).
The response provides details for each device/resource, including model, vendor, firmware version, host name, patch info, and vulnerability state.
This API is useful for drilling down from a vulnerability summary to the specific devices impacted, enabling targeted remediation and reporting.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getNCMFirmwareVulListAllSubGrid?apiKey=********&vulId=942
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| vulId | long | No | The unique identifier of the firmware vulnerability |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "rows": [
        {
            "Series": "[NA]",
            "resourceID": "2",
            "Version": "[NA]",
            "Model": "[NA]",
            "STATE": "Reported",
            "Vendor": "Fortinet",
            "vulid": "942",
            "HostName": "10.5.X.X",
            "PATCH": "Patch finding not supported for this vendor",
            "PATCH_ID": 13146782
        },
        {
            "Series": "[NA]",
            "resourceID": "4",
            "Version": "[NA]",
            "Model": "[NA]",
            "STATE": "Reported",
            "Vendor": "Juniper",
            "vulid": "376",
            "HostName": "10.5.X.X",
            "PATCH_ID": 13146782,
            "PATCH": "14.1R1"
        }
    ]
}
```
