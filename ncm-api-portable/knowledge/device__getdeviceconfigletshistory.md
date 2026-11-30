# Get Device Configlets History — NCM REST API

- Category: Device
- Endpoint: getDevConfiglets
- Method: GET
- Path: /api/json/ncmdevice/getDevConfiglets
- Anchor: getdeviceconfigletshistory
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdeviceconfigletshistory

## Description

This API returns the execution history of configuration scripts (Configlets) for a specific device. The response provides comprehensive information for each execution, including the status (Success or Failure), the description of the result, Audit ID, Configlet name, execution time, and Execution ID.
Note: You can use the EXECUTION_ID and RESOURCE_ID from this API response to download the Configlet execution PDF report via the NCMReportPDFGenerator API, or view detailed results using the detailedResult API.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getDevConfiglets?apiKey=********&deviceId=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "gridData": [
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 669,
            "TemplateName": "Show Version Script",
            "ExceutionId": 6,
            "ExecutedAt": "Nov 04, 2025 11:47 AM",
            "rid": 305
        },
        {
            "Status": "FAILURE",
            "Description": "Failure occured during the operation execution",
            "AuditId": 664,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 5,
            "ExecutedAt": "Nov 04, 2025 11:45 AM",
            "rid": 305
        },
        {
            "Status": "FAILURE",
            "Description": "Failure occured during the operation execution",
            "AuditId": 646,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 4,
            "ExecutedAt": "Nov 03, 2025 19:42 PM",
            "rid": 305
        },
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 644,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 3,
            "ExecutedAt": "Nov 03, 2025 19:40 PM",
            "rid": 305
        },
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 642,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 2,
            "ExecutedAt": "Nov 03, 2025 19:39 PM",
            "rid": 305
        },
        {
            "Status": "SUCCESS",
            "Description": "Script executed successfully",
            "AuditId": 640,
            "TemplateName": "Cisco_Show_Version_Script",
            "ExceutionId": 1,
            "ExecutedAt": "Nov 03, 2025 19:38 PM",
            "rid": 305
        }
    ]
}
```
