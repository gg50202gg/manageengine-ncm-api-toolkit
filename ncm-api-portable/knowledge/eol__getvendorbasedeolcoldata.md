# Get Vendor Based EOL Col Data — NCM REST API

- Category: EOL
- Endpoint: getVendorBasedEolColData
- Method: GET
- Path: /api/json/ncmeol/getVendorBasedEolColData
- Anchor: getvendorbasedeolcoldata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolcoldata

## Description

Retrieves the vendor-based EOL column data.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getVendorBasedEolColData?apiKey=********&vendor=Arista&eolMatchType=MODEL
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| vendor | - | yes | Specifies the vendor name used to filter and retrieve vendor-specific EOL records. |
| eolMatchType | - | yes | Specifies the type of matching condition applied when filtering EOL records. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "colModelList": [
        {
            "formatter": "redirectToDeviceSnapshotFormatter",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "HostName",
            "hidedlg": false,
            "width": 150,
            "index": "HostName",
            "label": "Host Name",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "redirectToDeviceSnapshotFormatter",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "IpAddress",
            "hidedlg": false,
            "width": 150,
            "index": "IpAddress",
            "label": "IP Address",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "cellValueEscapeFormat",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "DeviceTemplate",
            "hidedlg": false,
            "width": 250,
            "index": "DeviceTemplate",
            "label": "Device Template",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "cellValueEscapeFormat",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "Series",
            "hidedlg": false,
            "width": 150,
            "index": "Series",
            "label": "Series",
            "sortable": true,
            "onlyInCentral": false
        },
        {
            "formatter": "cellValueEscapeFormat",
            "search": true,
            "hidden": false,
            "classes": "jqgrid-selectable",
            "name": "Model",
... (209 lines total)
```
