# OS Version History CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportCSVGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportCSVGenerator
- Anchor: osversionhistorycsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorycsvxlsxreport

## Description

Generates and exports OS version history CSV/XLSX report

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OsVersionHistoryReport_RTab&DG_ID=1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | no | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
