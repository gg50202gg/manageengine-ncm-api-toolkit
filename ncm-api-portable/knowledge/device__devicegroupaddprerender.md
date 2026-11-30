# Device Group Add Prerender — NCM REST API

- Category: Device
- Endpoint: deviceGroupAddPreRender
- Method: GET
- Path: /api/json/ncmdevice/deviceGroupEditPreRender
- Anchor: devicegroupaddprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicegroupaddprerender

## Description

This API supplies all the essential information needed to update an existing device group using the addDeviceGroup API for editing purposes. The response includes QUERYID, a required parameter for edit operations, which links the device group to its associated devices in the backend. Specifically, QUERYID references a SQL select query used to fetch the selected devices for the group.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/deviceGroupEditPreRender?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
  "LoginId": 1,
  "AllUnselectedHostMap": {
    "1": "10.5.X.X",
    "2": "10.5.X.X",
    "3": "10.5.X.X",
    "4": "10.5.X.X",
    "301": "10.5.X.X",
    "302": "10.5.X.X",
    "303": "10.5.X.X",
    "304": "10.5.X.X",
    "305": "10.5.X.X",
    "306": "10.5.X.X",
    "307": "10.5.X.X",
    "308": "10.5.X.X",
    "310": "10.5.X.X",
    "602": "10.5.X.X",
    "603": "10.5.X.X"
  }
}
```
