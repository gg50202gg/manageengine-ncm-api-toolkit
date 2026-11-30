# Get Device Security Report — NCM REST API

- Category: Device
- Endpoint: getDevReport
- Method: POST
- Path: /api/json/ncmdevice/getDevReport
- Anchor: getdevicesecurityreport
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicesecurityreport

## Description

Get security report for Particular Device

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getDevReport?apiKey=********&deviceId=101&reportType=SecurityAuditReport
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | yes | Resource ID of the device for which security report need to be generated |
| reportType | - | yes | Type of the security report - Device Configuration or Security Audit |

## Sample response (HTTP 200)

```json
{"statusMsg":"Security audit report successfully generated for 10.5.X.X.","clientUrl":"http://test-123:8888/schedule_results/Nipper_Reports/SecurityAuditReport_For_23701_10.5.X.X.html","isNipperReport":false,"isSuccess":true}
```
