# Get Advance Report Details — NCM REST API

- Category: Reports
- Endpoint: getAdvReportDetails
- Method: GET
- Path: /api/json/ncmreports/getAdvReportDetails
- Anchor: getadvancereportdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#getadvancereportdetails

## Description

Retrieves the detailed column configuration for a specified advanced report by its report ID. Returns the list of all columns available for selection or display in the report.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getAdvReportDetails?apiKey=********&report_id=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| report_id | long | No | Identifier of the advanced report |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "columns_list": [
        {
            "name": "Backup Status",
            "id": "backup_status"
        },
        {
            "name": "Baseline Conflict",
            "id": "running_conflict"
        },
        {
            "name": "Compliance Status",
            "id": "compliance_status"
        },
        {
            "name": "Credentials Status",
            "id": "cred_validity"
        },
        {
            "name": "Custom Column 1",
            "id": "cc1"
        },
        {
            "name": "Custom Column 2",
            "id": "cc2"
        },
        {
            "name": "Custom Column 3",
            "id": "cc3"
        },
        {
            "name": "Device Template",
            "id": "dt_name"
        },
        {
            "name": "Device Type",
            "id": "device_type"
        },
        {
            "name": "End Of Sale Date",
            "id": "eo_sale"
        },
        {
            "name": "End Of Support Date",
            "id": "eo_support"
        },
        {
            "name": "Host Name",
            "id": "resourcename"
        },
        {
            "name": "IP Address",
            "id": "ipaddress"
        },
        {
            "name": "Image File Name",
            "id": "img_file"
        },
        {
            "name": "Last Backup at",
... (124 lines total)
```
