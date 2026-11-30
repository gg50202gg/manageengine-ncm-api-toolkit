# Custom Report Column Name and Model — NCM REST API

- Category: Reports
- Endpoint: getCustomReportColNameandModels
- Method: GET
- Path: /api/json/ncmreports/getCustomReportColNameandModels
- Anchor: customreportcolumnnameandmodel
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customreportcolumnnameandmodel

## Description

Retrieves metadata for the columns used in a specific custom (network or compliance) report, including display names and model configuration for each column.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getCustomReportColNameandModels?apiKey=********&REPORTID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTID | long | yes |  |

## Sample response (HTTP 200)

```json
{
    "reportType": "network_report",
    "dataUrl": "",
    "apiUrl": "/client/api/json/ncmreports/showCustomReportDetails",
    "colModelList": [
        {
            "search": false,
            "hidden": true,
            "name": "",
            "index": "",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "hostName",
            "index": "hostName",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "CPU",
            "index": "CPU",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Configuration Register",
            "index": "Configuration Register",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "DRAM Size",
            "index": "DRAM Size",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Flash Size",
            "index": "Flash Size",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Model Revision Number",
            "index": "Model Revision Number",
            "sortable": false
        },
        {
            "search": false,
            "hidden": false,
            "name": "Motherboard Assembly Number",
            "index": "Motherboard Assembly Number",
            "sortable": false
... (108 lines total)
```
