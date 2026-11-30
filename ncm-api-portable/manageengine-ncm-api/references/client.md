# NCM REST API — Client

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/client.html （1 個 API）

## 目錄

- [Get Api Client Grid](#getapiclientgrid) — `GET /api/json/ncmclient/getApiClientGrid`

<a id="getapiclientgrid"></a>
## Get Api Client Grid

- **Endpoint**: `getApiClientGrid`
- **Method**: `GET`
- **Path**: `/api/json/ncmclient/getApiClientGrid`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/client.html#getapiclientgrid

This API returns the configuration and metadata required to render a grid (table) in the client UI. It provides column definitions, display settings, grid-specific options, and references for data sources.

**範例 URL**

```
https://localhost:8066/api/json/ncmclient/getApiClientGrid?gridId="Devices"&gridTableId=101&apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| gridId | The unique ID of the grid configuration to fetch. | - | [p{L}p{N}-_s]+ | yes |
| gridTableId | The table identifier, used for referencing the grid instance. | - | [p{L}p{N}-_s]+ | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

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
... (截斷，完整共 392 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
