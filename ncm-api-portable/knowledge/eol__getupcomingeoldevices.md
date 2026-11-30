# Get Upcoming EOL Devices — NCM REST API

- Category: EOL
- Endpoint: getUpcomingEolDevices
- Method: GET
- Path: /api/json/ncmeol/getUpcomingEolDevices
- Anchor: getupcomingeoldevices
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getupcomingeoldevices

## Description

Retrieves the list of devices with upcoming EOL dates.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getUpcomingEolDevices?apiKey=********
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
        "upcomingEolDevices": [
            {
                "totalDevices": "2",
                "daysUntilEol": "58",
                "vendor": "Arista",
                "model": "DCS-7050SX3-48C8-F",
                "category": "Switch",
                "lastDateOfSupport": "2026-12-31"
            }
        ],
        "vendor": {
            "Arista": {
                "within_9_to_12_months": {
                    "displayName": "9 to 12 months",
                    "sortOrder": 4,
                    "count": 0
                },
                "within_6_to_9_months": {
                    "displayName": "6 to 9 months",
                    "sortOrder": 3,
                    "count": 0
                },
                "within_3_to_6_months": {
                    "displayName": "3 to 6 months",
                    "sortOrder": 2,
                    "count": 0
                },
                "within_3_months": {
                    "displayName": "Within 3 months",
                    "sortOrder": 1,
                    "count": 2
                }
            }
        },
        "category": {
            "Switch": {
                "within_9_to_12_months": {
                    "displayName": "9 to 12 months",
                    "sortOrder": 4,
                    "count": 0
                },
                "within_6_to_9_months": {
                    "displayName": "6 to 9 months",
                    "sortOrder": 3,
                    "count": 0
                },
                "within_3_to_6_months": {
                    "displayName": "3 to 6 months",
                    "sortOrder": 2,
                    "count": 0
                },
                "within_3_months": {
                    "displayName": "Within 3 months",
                    "sortOrder": 1,
                    "count": 2
                }
            }
        }
... (63 lines total)
```
