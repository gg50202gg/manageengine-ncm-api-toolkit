# Get Custom Column — NCM REST API

- Category: Settings
- Endpoint: getCustColumns
- Method: GET
- Path: /api/json/ncmsettings/getCustColumns
- Anchor: getcustomcolumn
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcustomcolumn

## Description

Retrieves all user-defined custom column configurations.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getCustColumns?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "COLUMN_NAME1": "Location",
  "COLUMN_NAME2": "Customer",
  "COLUMN_NAME3": "Group",
  "COLUMN_VALUE1": "TamilNadu",
  "COLUMN_VALUE2": "xyz",
  "COLUMN_VALUE3": "Group A"
}
```
