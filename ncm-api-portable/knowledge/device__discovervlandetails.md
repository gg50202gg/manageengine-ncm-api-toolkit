# Discover VLAN Details — NCM REST API

- Category: Device
- Endpoint: discoverVlanDetails
- Method: POST
- Path: /api/json/ncmdevice/discoverVlanDetails
- Anchor: discovervlandetails
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#discovervlandetails

## Description

This API initiates an VLAN update action for the specified device using SNMP protocol. Make sure that if right SNMP credentials were provided for the device.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/discoverVlanDetails?apiKey=********&resourceId=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "VLAN discovery initiated successfully. Please refresh the widget after sometime",
    "isSuccess": true
}
```
