# Add Discovered Devices — NCM REST API

- Category: Settings
- Endpoint: addDiscoveredResources
- Method: POST
- Path: /api/json/ncmsettings/addDiscoveredResources
- Anchor: adddiscovereddevices
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#adddiscovereddevices

## Description

Adds devices discovered through discovery reports into the NCM device inventory.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/addDiscoveredResources?apiKey=********&REPORTIDS=[101,102]&PROFILEID=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTIDS | JSONArray | No | List of discovery report IDs from which devices should be imported. |
| PROFILEID | long | No | Credential profile ID that needs to associated with the devices added |

## Sample response (HTTP 200)

```json
{
  "deviceCount": 1,
  "isSuccess": true
}
```
