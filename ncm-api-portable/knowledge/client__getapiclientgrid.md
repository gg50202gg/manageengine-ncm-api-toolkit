# Get Api Client Grid — NCM REST API

- Category: Client
- Endpoint: getApiClientGrid
- Method: GET
- Path: /api/json/ncmclient/getApiClientGrid
- Anchor: getapiclientgrid
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/client.html#getapiclientgrid

## Description

This API returns the configuration and metadata required to render a grid (table) in the client UI. It provides column definitions, display settings, grid-specific options, and references for data sources.

## Example URL

```
https://localhost:8066/api/json/ncmclient/getApiClientGrid?gridId="Devices"&gridTableId=101&apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| gridId | - | yes | The unique ID of the grid configuration to fetch. |
| gridTableId | - | No | The table identifier, used for referencing the grid instance. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "dataUrl": "",
    "listcolNamesList": [],
    "colModelList": [
        {
            "formatter": "",
            "search": "",
            "hidden": true,
            "displayName": "",
            "classes": "",
            "searchtype": "",
            "hidedlg": true,
            "name": "id",
            "index": "id",
            "sortable": ""
        },
        {
            "formatter": "credentialFormatter1",
            "search": false,
            "hidden": false,
            "displayName": "",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "CRED_VALIDITY",
            "width": 60,
            "index": "CRED_VALIDITY",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": false,
            "hidden": true,
            "displayName": "",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "VALIDITY",
            "index": "VALIDITY",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": false,
            "hidden": true,
            "displayName": "",
            "classes": "",
            "searchtype": "",
            "hidedlg": true,
            "name": "PROTOCOL_DISPLAYNAME",
            "index": "PROTOCOL_DISPLAYNAME",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": true,
            "displayName": "",
            "classes": "",
            "searchtype": "",
... (392 lines total)
```
