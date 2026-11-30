# Get EOL Filter Details — NCM REST API

- Category: EOL
- Endpoint: getEolFilterDetails
- Method: GET
- Path: /api/json/ncmeol/getEolFilterDetails
- Anchor: geteolfilterdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#geteolfilterdetails

## Description

Retrieves the EOL filter details.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getEolFilterDetails?apiKey=********&DG_ID=1&eolStatus=EXPIRED&eolMatchType=MODEL
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Specifies the device group ID (DG_ID) used to identify the device group. |
| eolStatus | - | yes | Specifies the EOL status of the device or model. |
| eolFilters | JSONObject | No | Specifies the filter criteria used to retrieve EOL data. |
| isVendorBased | boolean | No | Specifies whether to retrieve EOL data based on the vendor. |
| vendor | - | No | Specifies the vendor name used to filter EOL data. |
| eolMatchType | - | yes | Specifies the matching criteria used to filter EOL records. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "data": [
        {
            "name": "Vendor",
            "options": [],
            "id": "Vendor",
            "filterType": "multiSelect",
            "apiParam": "vendor_name"
        },
        {
            "name": "Device Template",
            "options": [],
            "id": "DeviceTemplate",
            "filterType": "multiSelect",
            "apiParam": "dt_name"
        },
        {
            "name": "Series",
            "options": [],
            "id": "Series",
            "filterType": "multiSelect",
            "apiParam": "series"
        },
        {
            "name": "Model",
            "options": [],
            "id": "Model",
            "filterType": "multiSelect",
            "apiParam": "model"
        },
        {
            "name": "End Of Sale Date",
            "options": [
                {
                    "name": "Today",
                    "value": "TODAY"
                },
                {
                    "name": "Yesterday",
                    "value": "YESTERDAY"
                },
                {
                    "name": "Last 7 days",
                    "value": "LAST_7_DAYS"
                },
                {
                    "name": "Last 30 days",
                    "value": "LAST_30_DAYS"
                },
                {
                    "name": "Last 60 days",
                    "value": "LAST_60_DAYS"
                },
                {
                    "name": "Last 90 days",
                    "value": "LAST_90_DAYS"
                },
                {
                    "name": "Last 365 Days",
                    "value": "LAST_365_DAYS"
... (169 lines total)
```
