# Get FV Cve Severity Status — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulCveSeverityStatus
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulCveSeverityStatus
- Anchor: getfvcveseveritystatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvcveseveritystatus

## Description

Returns an overview of firmware vulnerabilities grouped by on CVEs (vulnerabilities).
Provides counts for critical, important, moderate, and low severity vulnerabilities, including exploit-specific counts for each level.
The response includes aggregated CVE statistics, display labels, color coding, and supports optional customized views.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulCveSeverityStatus?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomizeDataViewName
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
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
    "Label": "Vulnerabilities Count",
    "moderateCveCount": 189,
    "Data": [
        [
            "Critical",
            35
        ],
        [
            "Important",
            192
        ],
        [
            "Moderate",
            189
        ],
        [
            "Low",
            10
        ]
    ],
    "totalCount": 426,
    "exploitModerateCount": 0,
    "exploitImportantCount": 1,
    "importantCveCount": 192,
    "DescriptionName": "Vulnerabilities",
    "exploitCriticalCount": 1,
    "criticalCveCount": 35,
    "lowCveCount": 10,
    "exploitLowCount": 0
}
```
