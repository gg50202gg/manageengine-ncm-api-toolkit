# BackUp Status PDF Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportPDFGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportPDFGenerator
- Anchor: backupstatuspdfreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatuspdfreport

## Description

Generates and exports a PDF report for network backup status.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&FILTER_VALUE=SUCCESS,FAILURE
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. Allowed Values: BackupStatusReport_RTab |
| FILTER_VALUE | - | No | Filter to select specific backup statuses for the report. Allowed values: ALL, SUCCESS, FAILURE, NOTSTARTED |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
