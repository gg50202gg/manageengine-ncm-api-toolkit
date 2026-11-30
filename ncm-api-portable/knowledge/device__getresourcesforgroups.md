# Get Resources For Groups — NCM REST API

- Category: Device
- Endpoint: getResourcesForGroups
- Method: GET
- Path: /api/json/ncmdevice/getResourcesForGroups
- Anchor: getresourcesforgroups
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getresourcesforgroups

## Description

This API is useful for retrieving the RESOURCEIDs of all devices associated with the specified device groups. If a device belongs to multiple groups, its RESOURCEID will appear only once in the response, ensuring there are no duplicates.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getResourcesForGroups?apiKey=********&DEVICE_GROUP_ID=[201,202,203]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_GROUP_ID | JSONArray | No | List of device group IDs. This value can be obtained from the response of getDeviceGroupsList API. |

## Sample response (HTTP 200)

```json
{
    "Resources": [
        603,
        1,
        2,
        3,
        4,
        307,
        310,
        308,
        306,
        302,
        304,
        301,
        303,
        602,
        305
    ]
}
```
