# Get Advance Report Meta — NCM REST API

- Category: Reports
- Endpoint: getAdvReportMeta
- Method: GET
- Path: /api/json/ncmreports/getAdvReportMeta
- Anchor: getadvancereportmeta
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportmeta

## Description

Retrieves metadata about a specific advanced report, including the report description, type, column names, and details about each column’s configuration.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getAdvReportMeta?apiKey=********&report_id=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| report_id | long | yes | Identifier of the advanced report |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "report_id": 5,
    "report_desc": "This report contains inventory data of all Juniper devices in your network",
    "report_type": "NETWORK",
    "column_names": [
        "",
        "Host Name",
        "IP Address",
        "Series",
        "Model",
        "OS Type",
        "OS Version",
        "Last Operation Status",
        "Compliance Status",
        ""
    ],
    "report_name": "Juniper Inventory Report",
    "column_models": [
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
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "Host Name",
            "classes": "",
            "searchtype": "",
            "name": "resourcename",
            "index": "NCMResource__RESOURCENAME",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "IP Address",
            "classes": "",
            "searchtype": "",
            "name": "ipaddress",
            "index": "NCMResource__ADDRESS",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "Series",
            "classes": "",
            "searchtype": "",
            "name": "series",
... (132 lines total)
```
