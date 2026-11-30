# Get Device Audit Filter Details — NCM REST API

- Category: Reports
- Endpoint: getDeviceAuditFilterDetails
- Method: GET
- Path: /api/json/ncmreports/getDeviceAuditFilterDetails
- Anchor: getdeviceauditfilterdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getdeviceauditfilterdetails

## Description

Retrieves the available filter details for the Device Audit report.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getDeviceAuditFilterDetails?apiKey=********&DG_ID=1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | ID of the device group |

## Sample response (HTTP 200)

```json
{
    "data": [
        {
            "name": "Operation Performed",
            "options": [
                {
                    "name": "Backup",
                    "value": "Backup"
                },
                {
                    "name": "Compliance Check",
                    "value": "Compliance Check"
                },
                {
                    "name": "System location & Description Update",
                    "value": "System location & Description Update"
                }
            ],
            "id": "OPERATIONNAME",
            "filterType": "multiSelect",
            "apiParam": "OPERATIONNAME"
        },
        {
            "name": "Invoked By",
            "options": [
                {
                    "name": "admin",
                    "value": "admin"
                }
            ],
            "id": "INVOKEDBY",
            "filterType": "multiSelect",
            "apiParam": "INVOKEDBY"
        },
        {
            "name": "Executed At",
            "options": [
                {
                    "name": "Today",
                    "value": "TODAY"
                },
                {
                    "name": "Yesterday",
                    "value": "YESTERDAY"
                },
                {
                    "name": "Last 7 days",
                    "value": "LAST_7_DAYS"
                },
                {
                    "name": "Last 30 days",
                    "value": "LAST_30_DAYS"
                },
                {
                    "name": "Last 60 days",
                    "value": "LAST_60_DAYS"
                },
                {
                    "name": "Last 90 days",
                    "value": "LAST_90_DAYS"
... (73 lines total)
```
