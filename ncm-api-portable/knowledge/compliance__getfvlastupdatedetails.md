# Get FV Last Update Details — NCM REST API

- Category: Compliance
- Endpoint: getFVLastUpdatedDetails
- Method: GET
- Path: /api/json/ncmcompliance/getFVLastUpdatedDetails
- Anchor: getfvlastupdatedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvlastupdatedetails

## Description

Retrieves the last and next scheduled update times, current sync status messages, and database sync configuration for the firmware vulnerability database.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFVLastUpdatedDetails?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "nextUpdateTime_monthDay": "Nov 16, 2025",
    "stratusConnFailure": "false",
    "lastUpdateStatus": "SUCCESS",
    "nextUpdateTime_time": "03:00:00",
    "lastUpdateTime": "Nov 12, 2025 03:00:00",
    "isSuccess": true
}
```
