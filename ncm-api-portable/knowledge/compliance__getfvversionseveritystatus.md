# Get FV Version Severity Status — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulVersionSeverityStatus
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulVersionSeverityStatus
- Anchor: getfvversionseveritystatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversionseveritystatus

## Description

Returns a summary of vulnerable firmware information grouped by OS version. The response provides counts of vulnerable firmware versions affected by each severity category (critical, important, moderate, low), exploit-specific version counts, color coding, and additional metadata.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulVersionSeverityStatus?apiKey=********&DG_ID=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | yes | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | String | No | Indicates the specific report type and the page or tab within the application from which the report was generated. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "Color": [
        "#F34848",
        "#FAAD5A",
        "#FFE89E",
        "#AC4CAB"
    ],
    "Label": "Vulnerable Firmware Versions Count",
    "moderateCveCount": 0,
    "Data": [
        [
            "Critical",
            3,
            "#F34848"
        ],
        [
            "Important",
            0,
            "#FAAD5A"
        ],
        [
            "Moderate",
            0,
            "#FFE89E"
        ],
        [
            "Low",
            0,
            "#AC4CAB"
        ]
    ],
    "totalCount": 1,
    "exploitModerateCount": 0,
    "exploitImportantCount": 0,
    "importantCveCount": 0,
    "DescriptionName": "Firmware Versions",
    "exploitCriticalCount": 2,
    "criticalCveCount": 3,
    "lowCveCount": 0,
    "exploitLowCount": 0
}
```
