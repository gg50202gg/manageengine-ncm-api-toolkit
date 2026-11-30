# Get Compliance Popup Table — NCM REST API

- Category: Compliance
- Endpoint: getCompliancePopupTable
- Method: GET
- Path: /api/json/v2/ncmcompliance/getCompliancePopupTable
- Anchor: getcompliancepopuptable
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompliancepopuptable

## Description

Returns list resources that has filtered status as it's compliance status along with meta result data like success count, critical count etc,.

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/getCompliancePopupTable?apiKey=********&status=Violation
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| status | - | No | Used to filter data based on compliance status |
| DG_ID | long | No | Unique identifier of the device group |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "rows": [
        {
            "WARNING_COUNT": 0,
            "ATTENTION_COUNT": 0,
            "COMPLIANCE_STATUS": "VIOLATION",
            "CRITICAL_COUNT": 0,
            "SUCCESS_COUNT": 0,
            "RESOURCENAME": "ncmd-JJJ-K",
            "LAST_CHECKED_TIME": "2025-11-19 14:09:07.674",
            "id": 8,
            "NOT_APPLICABLE_COUNT": 0,
            "MAJOR_COUNT": 0
        }
    ]
}
```
