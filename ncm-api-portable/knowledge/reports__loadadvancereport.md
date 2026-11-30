# Load Advance Report — NCM REST API

- Category: Reports
- Endpoint: loadAdvReport
- Method: GET
- Path: /api/json/ncmreports/loadAdvReport
- Anchor: loadadvancereport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#loadadvancereport

## Description

Retrieves the result data for the specified advanced report by its unique report ID.Retrieve all current report rows and field values for a given advanced report. Data fields returned correspond to the columns selected/configured for the report.

## Example URL

```
http://localhost:8060/api/json/ncmreports/loadAdvReport?apiKey=********&report_id=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| report_id | long | yes | Identifier of the advanced report |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "ipaddress": "10.5.X.X",
            "series": "[NA]",
            "os_type": "JunOS",
            "os_version": "[NA]",
            "OPERATIONSTATUS": "FAILURE",
            "OPERATIONTYPE": "ScriptExecution",
            "model": "[NA]",
            "id": 4,
            "resourcename": "10.5.X.X",
            "compliance_status": "Violation"
        }
    ]
}
```
