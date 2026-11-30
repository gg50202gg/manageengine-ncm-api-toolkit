# Get EOL Summary — NCM REST API

- Category: EOL
- Endpoint: getEolSummary
- Method: GET
- Path: /api/json/ncmeol/getEolSummary
- Anchor: geteolsummary
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolsummary

## Description

Retrieves the EOL summary details.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getEolSummary?apiKey=********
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
        "Juniper": {
            "announced": {
                "displayName": "Announced",
                "sortOrder": 3,
                "count": 0
            },
            "expired": {
                "displayName": "Expired",
                "sortOrder": 1,
                "count": 0
            },
            "unverified": {
                "displayName": "Unverified",
                "sortOrder": 4,
                "count": 1
            },
            "active": {
                "displayName": "Active",
                "sortOrder": 5,
                "count": 0
            },
            "sale_discontinued": {
                "displayName": "Sale Discontinued",
                "sortOrder": 2,
                "count": 0
            }
        },
        "HP": {
            "announced": {
                "displayName": "Announced",
                "sortOrder": 3,
                "count": 0
            },
            "expired": {
                "displayName": "Expired",
                "sortOrder": 1,
                "count": 0
            },
            "unverified": {
                "displayName": "Unverified",
                "sortOrder": 4,
                "count": 4
            },
            "active": {
                "displayName": "Active",
                "sortOrder": 5,
                "count": 0
            },
            "sale_discontinued": {
                "displayName": "Sale Discontinued",
                "sortOrder": 2,
                "count": 0
            }
        },
        "Cisco": {
            "announced": {
                "displayName": "Announced",
                "sortOrder": 3,
... (221 lines total)
```
