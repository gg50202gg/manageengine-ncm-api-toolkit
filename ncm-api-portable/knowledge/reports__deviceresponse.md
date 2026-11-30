# Device Response — NCM REST API

- Category: Reports
- Endpoint: getDevResponse
- Method: GET
- Path: /api/json/ncmreports/getDevResponse
- Anchor: deviceresponse
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deviceresponse

## Description

Retrieves the detailed response or result for a specific operation performed on a device. Use the `OperationId` value from a corresponding entry in the Device Audit Report to view the audit info, command, and device feedback for that operation.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getDevResponse?apiKey=********&DeviceId=2&OperationId=10001
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DeviceId | long | No | Device resource ID for which the operation was performed. |
| OperationId | long | No | Operation ID, obtained from the Device Audit Report response, representing the specific action to query. |

## Sample response (HTTP 200)

```json
{
    "AUDIT_INFO_AVAILABLE": true,
    "Contents": "[RESPONSE_START][RESPONSE_END][COMMAND_START]Device response not available.[COMMAND_END]",
    "RESOURCENAME": "10.5.X.X",
    "COMMAND_RESPONSE": [
        {
            "DEVICE_RESPOSE": [
                ""
            ],
            "commandClassCode": "green_Code",
            "COMMAND": "Device response not available.",
            "responseClassCode": "grey_Code"
        }
    ],
    "isSuccess": true
}
```
