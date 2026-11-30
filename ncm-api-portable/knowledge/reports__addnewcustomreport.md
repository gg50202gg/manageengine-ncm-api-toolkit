# Add New Custom Report — NCM REST API

- Category: Reports
- Endpoint: addNewCustomReport
- Method: POST
- Path: /api/json/ncmreports/addNewCustomReport
- Anchor: addnewcustomreport
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#addnewcustomreport

## Description

Creates a new custom report for network devices or device groups. Reports can be tailored using columns, device selections, criteria, and compliance policies/rules. Users can:
- Select Devices or Device Groups: Handpick specific devices or choose device groups to include in the report.
- Choose Columns & Compliance Options: Select exactly which columns (data fields) or compliance options to display in the report.

## Example URL

```
http://localhost:8060/api/json/ncmreports/addNewCustomReport?apiKey=********&REPORTNAME=NetworkReport1&DESCRIPTION=Devices%20health%20check&REPORTOPTION=Device&REPORTTYPE=network_report&SELECTEDDEVICES=[1001,1002,1003]&DEVICETYPE=14&SELECTEDREPORTCOLS=[resourcename,ipaddress,os_version,backup_status]&IS_ADD=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTNAME | - | No | Name of the report |
| DESCRIPTION | - | No | Description of the report |
| REPORTOPTION | - | No | Report scope. Must be `Device` or `DeviceGroup` |
| REPORTTYPE | - | No | Type of the report.Must be `network_report` or `compliance_report` |
| SELECTEDDEVICES | JSONArray | No | Resource ids of the devices |
| DEVICETYPE | long | No | Device type |
| SELECTEDDEVICEGROUP | long | No | Device Group ID for filtering devices by group. |
| SELECTEDREPORTCOLS | JSONArray | No | Array of selected columns |
| SELECTEDRULES | JSONArray | No | Array of selected rules |
| SELECTEDRULEGROUPS | JSONArray | No | Array of selected rule groups |
| SELECTEDPOLICIES | JSONArray | No | Array of selected policies |
| SHOWONLY | - | No | For Compliance report. Allowed Values: `ALL_RULES`, `VIOLATED_RULES_ONLY`, or `COMPLIANT_RULES_ONLY`. |
| IS_ADD | boolean | No | Flag to indicate report creation |
| REPORTID | long | No | Unique identifier for the custom report. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Report has been successfully added","isSuccess":true}
```
