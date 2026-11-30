# Get Interface VLAN Last Change Details — NCM REST API

- Category: Device
- Endpoint: getIntfVlanLastChangeDetails
- Method: GET
- Path: /api/json/ncmdevice/getIntfVlanLastChangeDetails
- Anchor: getinterfacevlanlastchangedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getinterfacevlanlastchangedetails

## Description

This API retrieves the last updated timestamps for both the Interfaces and VLAN data of the specified device.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getIntfVlanLastChangeDetails?apiKey=********&resourceId=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "vlanLastUpdate": "Nov 11, 2025 04:06 PM",
    "intfLastUpdate": "Nov 11, 2025 03:13 PM"
}
```
