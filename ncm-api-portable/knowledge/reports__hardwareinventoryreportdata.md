# Hardware Inventory Report Data — NCM REST API

- Category: Reports
- Endpoint: getNetworkInvReport
- Method: GET
- Path: /api/json/ncmreports/getNetworkInvReport
- Anchor: hardwareinventoryreportdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#hardwareinventoryreportdata

## Description

Retrieves the hardware inventory report for devices in the network. Supports device group filtering, pagination, and optional prerendering for report customization. Returns summary info, device details (including hardware, vendor, OS, interfaces), and links for exporting the data (PDF/CSV).

## Example URL

```
http://localhost:8060/api/json/ncmreports/getNetworkInvReport?apiKey=********&DG_ID=1&PAGE_NO=1&PAGE_SIZE=10
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| PAGE_NO | int | No | Page number for pagination. Used in conjunction with `PAGE_SIZE` |
| PAGE_SIZE | int | No | Number of records per page for pagination. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| PRERENDERS | boolean | No | If `true`, enables prerendered view for export. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DEVICE_GROUP_ID=1",
    "CUSTOMIZE_DATA_VIEWNAME": "HardwareInventoryReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": true
        },
        {
            "value": "Backup Failure Group",
            "key": "4",
            "selected": false
        },
        {
            "value": "Chennai Devices Group",
            "key": "306",
            "selected": false
        },
        {
            "value": "Chennai DG",
            "key": "307",
            "selected": false
        },
        {
            "value": "CIS Cisco ASA Group",
            "key": "6",
            "selected": false
        },
        {
            "value": "CIS Cisco IOS Group",
            "key": "5",
            "selected": false
        },
        {
            "value": "Cisco Only Group",
            "key": "305",
            "selected": false
        },
        {
            "value": "CiscoRouter Group",
            "key": "2",
            "selected": false
        }
    ],
    "START_INDEX": 1,
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=HardwareInventoryReport_RTab&DEVICE_GROUP_ID=1&DG_ID=",
... (895 lines total)
```
