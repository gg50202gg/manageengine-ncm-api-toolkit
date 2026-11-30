# BackUp Status XLSX Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportXLSGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportXLSGenerator
- Anchor: backupstatusxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatusxlsxreport

## Description

Generates and exports the Network Backup Status Report in XLS format.
It provides detailed results of device configuration backups, showing the number of devices that are successfully backed up, have failed backups, or have not started backups, grouped by device group.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&DG_ID=101&FILTER_VALUE=ALL
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| FILTER_VALUE | - | No | Status filter for backup results. Restricts the report to show only the chosen backup status (or combination). / ALL, SUCCESS, FAILURE, NOTSTARTED, SUCCESS,FAILURE, FAILURE,NOTSTARTED, SUCCESS,NOTSTARTED |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
