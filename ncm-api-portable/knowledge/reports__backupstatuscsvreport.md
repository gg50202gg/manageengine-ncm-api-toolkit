# BackUp Status CSV Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportCSVGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportCSVGenerator
- Anchor: backupstatuscsvreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#backupstatuscsvreport

## Description

This API is used to generate and fetch the Network Backup Status Report, which provides statistics on configuration backup operations for devices. The report groups results by device group and shows the number of devices successfully backed up, the number of backup failures, and devices not backed up. It can be filtered by device group and backup status using query parameters. This report export data in csv format

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=BackupStatusReport_RTab&DG_ID=1&FILTER_VALUE=ALL
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| FILTER_VALUE | - | No | Status filter for backup results. Restricts the report to show only the chosen backup status (or combination). / ALL, SUCCESS, FAILURE, NOTSTARTED, SUCCESS,FAILURE, FAILURE,NOTSTARTED, SUCCESS,NOTSTARTED |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| TIME_DURATION | - | No | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". |
| START_TIME | long | No | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| END_TIME | long | No | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| exportType | - | No | File format of the exported report.Allowed values : csv or xlsx |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
