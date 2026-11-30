# OS Version History PDF Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportPDFGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportPDFGenerator
- Anchor: osversionhistorypdfreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#osversionhistorypdfreport

## Description

Generates PDF of OS version history.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OsVersionHistoryReport_RTab&DG_ID=1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| DG_ID | long | No | Device Group ID for which the report is generated. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
