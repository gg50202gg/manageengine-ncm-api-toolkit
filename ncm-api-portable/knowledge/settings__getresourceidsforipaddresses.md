# Get ResourceIds for IPAddresses — NCM REST API

- Category: Settings
- Endpoint: getResourceIdsForIps
- Method: GET
- Path: /api/json/ncmsettings/getResourceIdsForIps
- Anchor: getresourceidsforipaddresses
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getresourceidsforipaddresses

## Description

Retrieves the resource IDs corresponding to the given device IP addresses.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getResourceIdsForIps?apiKey=********&IPADDRESS=[10.5.x.x,10.5.x.x]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| IPADDRESS | JSONArray | yes | List of one or more IP addresses for which the NCM resource IDs are to be fetched. |

## Sample response (HTTP 200)

```json
{
  "resourceIds": [
    609
  ]
}
```
