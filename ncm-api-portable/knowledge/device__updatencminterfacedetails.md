# Update NCM Interface Details — NCM REST API

- Category: Device
- Endpoint: updateNCMInterfaceDetails
- Method: POST
- Path: /api/json/ncmdevice/updateNCMInterfaceDetails
- Anchor: updatencminterfacedetails
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatencminterfacedetails

## Description

This API initiates an interface update action for the specified device. The interfaces are populated via REST, SNMP, or CLI protocols based on credentials that were associated to the device.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/updateNCMInterfaceDetails?apiKey=********&resourceId=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Interface discovery initiated successfully. Please refresh the widget after sometime",
    "isSuccess": true
}
```
