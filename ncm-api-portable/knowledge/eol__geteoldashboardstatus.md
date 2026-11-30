# Get EOL Dashboard Status — NCM REST API

- Category: EOL
- Endpoint: getEolDashboardStats
- Method: GET
- Path: /api/json/ncmeol/getEolDashboardStats
- Anchor: geteoldashboardstatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteoldashboardstatus

## Description

Retrieves the EOL dashboard statistics.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getEolDashboardStats?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "data": {
        "REPLACEMENT_AVAIL_COUNT": 0,
        "UNVERIFIED": 16,
        "totalDevices": 16,
        "REPLACEMENT_NOT_AVAIL_COUNT": 16,
        "NOTACTIVE": 16,
        "VERIFIED": 0
    },
    "isSuccess": true
}
```
