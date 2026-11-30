# Get Snap Shot FV Details — NCM REST API

- Category: Compliance
- Endpoint: getSnapshotFirmwareVulnerabilityDetails
- Method: GET
- Path: /api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails
- Anchor: getsnapshotfvdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getsnapshotfvdetails

## Description

Retrieves a snapshot listing of firmware vulnerabilities affecting a specific device/resource.
For the provided resource ID, the response includes paginated vulnerability records with CVE details, vulnerability type, score, severity, and firmware version.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getSnapshotFirmwareVulnerabilityDetails?apiKey=********&resourceId=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | No | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "total": 10,
    "records": "92",
    "page": 1,
    "rows": [
        {
            "cell": [
                305,
                "CVE-2017-12240",
                "CVE-2017-12240",
                [
                    "Denial Of Service"
                ],
                9.8,
                "Critical",
                "15.4(3)M8"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2020-3198",
                "CVE-2020-3198",
                [
                    "Execute Code"
                ],
                9.8,
                "Critical",
                "15.6(3)M2a"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2020-3258",
                "CVE-2020-3258",
                [
                    "Execute Code"
                ],
                9.8,
                "Critical",
                "15.6(3)M2a"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2025-20363",
                "CVE-2025-20363",
                [],
                9,
                "Critical",
                "NA"
            ]
        },
        {
            "cell": [
                305,
                "CVE-2020-3205",
                "CVE-2020-3205",
... (1197 lines total)
```
