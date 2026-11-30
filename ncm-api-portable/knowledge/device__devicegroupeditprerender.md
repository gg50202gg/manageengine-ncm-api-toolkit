# Device Group Edit Prerender — NCM REST API

- Category: Device
- Endpoint: deviceGroupEditPreRender
- Method: GET
- Path: /api/json/ncmdevice/deviceGroupEditPreRender
- Anchor: devicegroupeditprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#devicegroupeditprerender

## Description

This API supplies all the essential information needed to update an existing device group using the addDeviceGroup API for editing purposes. The response includes QUERYID, a required parameter for edit operations, which links the device group to its associated devices in the backend. Specifically, QUERYID references a SQL select query used to fetch the selected devices for the group.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/deviceGroupEditPreRender?apiKey= ********&DEVICE_GROUP_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_GROUP_ID | long | yes | The ID of the device group for which details are required to perform an update action using addDeviceGroup API. This value can be obtained from the response of getDeviceGroupsList API. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "CREATED_BY": "admin",
  "tagDisplayName": "Chennai",
  "GLOBAL_DEVICE_GROUP": true,
  "LoginId": 1,
  "DG_TYPE": "Static_Group",
  "QUERYID": 611,
  "DG_DESCRIPTION": "Chennai Devices Group",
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
  },
  "DEVICE_GROUP_ID": "306",
  "DEVICE_GROUP_NAME": "Chennai Devices Group"
}
```
