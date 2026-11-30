# Edit Advance Report — NCM REST API

- Category: Reports
- Endpoint: editAdvReport
- Method: POST
- Path: /api/json/ncmreports/editAdvReport
- Anchor: editadvancereport
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#editadvancereport

## Description

Allows editing of an existing advanced report for network devices. Users specify the report to edit using the report ID and filter ID.

## Example URL

```
http://localhost:8060/api/json/ncmreports/editAdvReport?apiKey=********&report_id=103&filter_id=203&filter_type=criteria&type=NETWORK&report_name=EditedReport&is_public=true&criteria_expression=os_version=15.x&selected_ids=[1001,1002]&sel_columns=[resourcename,ipaddress,os_version,backup_status]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| report_id | long | yes | Identifier of the advanced report to edit |
| filter_id | long | yes | Identifier of the advanced report filter |
| report_name | - | No | Name of the report. Allowed characters: letters, numbers, non-BasicLatin, `-`, `_`, `.`, spaces. Max 1000 chars. |
| report_desc | - | No | Description of the report. ncmBasicTextChars. Max 1000 chars. |
| is_public | boolean | No | Whether the report is public or private. |
| similar_devices | boolean | No | (Optional) Whether to consider similar devices. |
| filter_type | - | yes | Filter scope: one of `device`, `device_group`, or `criteria`. |
| type | - | yes | Report type. Only "NETWORK" is supported. |
| criteria_expression | - | No | Custom criteria expression, alphanumeric and spaces only. Max 100000 chars. |
| criteria_list | JSONArray | No | Describes the template structure for advanced report filter criteria. JSON Template: filter_criteria { "column_id": "string, must match ncmAdvReportColumns regex", "value": "string value to filter on", "comparator": "and/or", "condition": "EQUAL/NOT_EQUAL/LIKE/STARTS_WITH/ENDS_WITH/NOT_LIKE" } Field Details column_id Type: String Must match the ncmAdvReportColumns regex. Specifies the report or data column to apply the filter on. value Type: String The value to compare or match to the selected column. comparator Allowed values: and, or Logical operator for combining multiple filter criteria. condition Allowed values: EQUAL, NOT_EQUAL, LIKE, STARTS_WITH, ENDS_WITH, NOT_LIKE Specifies the type of match or comparison for the value. Allowed Columns (ncmAdvReportColumns regex) ^(resourcename/ipaddress/vendor_name/device_type/dt_name/series/model/os_type/os_version/mac_address/img_file/serial_number/backup_status/compliance_status/startup_conflict/running_conflict/oper_status/managed/cred_validity/protocol_combination/syslog_status/sys_location/sys_desc/sys_contact/eo_sale/eo_support/last_backup/cc1/cc2/cc3/probe_name/replacement_product)$ |
| selected_ids | JSONArray | No | List of selected resource IDs. Array size 1-5000. |
| sel_columns | JSONArray | No | List of selected columns. Allowed columns (Regex): ^(resourcename/ipaddress/vendor_name/device_type/dt_name/series/model/os_type/os_version/mac_address/img_file/serial_number/backup_status/compliance_status/startup_conflict/running_conflict/oper_status/managed/cred_validity/protocol_combination/syslog_status/sys_location/sys_desc/sys_contact/eo_sale/eo_support/last_backup/cc1/cc2/cc3/probe_name)$ |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Advanced Report test edited successfully","isSuccess":true}
```
