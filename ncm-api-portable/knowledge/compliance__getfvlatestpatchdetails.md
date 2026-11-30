# Get FV Latest Patch Details — NCM REST API

- Category: Compliance
- Endpoint: getVulnLatestPatchDetails
- Method: GET
- Path: /api/json/ncmcompliance/getVulnLatestPatchDetails
- Anchor: getfvlatestpatchdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvlatestpatchdetails

## Description

Returns details of the latest available firmware vulnerability patch for a specified device.
The response provides the hostname, vendor, OS type, current OS version, and the latest patch version available for the device.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getVulnLatestPatchDetails?apiKey=********&rsId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| rsId | long | yes | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "HOSTNAME": "172.1.1.1",
    "vendor": "aruba",
    "osType": "arubaos",
    "LATEST_PATCH": "YC.16.11.0016",
    "osversion": "kb.16.11.2",
    "isSuccess": true
}
```
