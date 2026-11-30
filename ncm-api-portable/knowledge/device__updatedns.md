# Update DNS — NCM REST API

- Category: Device
- Endpoint: updateDNS
- Method: POST
- Path: /api/json/ncmdevice/updateDNS
- Anchor: updatedns
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedns

## Description

This API facilitates updating device hostnames by performing reverse DNS lookups to obtain the corresponding hostname for each provided IP address of the specified devices.
Note: In case of failure, IP Address will be updated as Hostname.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/updateDNS?apiKey=********&RESOURCEID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | JSONArray | No | The resource IDs of the devices whose Hostnames should be updated by performing reverse DNS lookup. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Host Name Updated Successfully Using DNS Server.",
    "isSuccess": true
}
```
