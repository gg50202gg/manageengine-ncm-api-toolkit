# Device MGMT Status Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getDevMgmtStatusPrerender
- Method: GET
- Path: /api/json/ncmreports/getDevMgmtStatusPrerender
- Anchor: devicemgmtstatusreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicemgmtstatusreportprerender

## Description

Retrieves metadata and configuration details for the Device Management Status Report. The response includes device group information, export URLs for PDF/CSV, report identifiers, and other parameters needed for report generation or UI integration. The report can be filtered by device group.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getDevMgmtStatusPrerender?apiKey=********&DG_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=DeviceManagementStatusReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceManagementStatusReport_RTab",
    "LoginId": 1,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": false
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
            "selected": true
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
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=DeviceManagementStatusReport_RTab&DEVICE_GROUP_ID=&DG_ID=",
    "SHOW_ONLY_PUBLIC_DEVICE_GROUP": false,
... (74 lines total)
```
