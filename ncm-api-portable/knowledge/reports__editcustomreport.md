# Edit Custom Report — NCM REST API

- Category: Reports
- Endpoint: editCustomReport
- Method: POST
- Path: /api/json/ncmreports/editCustomReport
- Anchor: editcustomreport
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#editcustomreport

## Description

Retrieves detailed information about an already added (existing) custom report. The response returns all relevant metadata, selected devices, compliance settings, device types, and other report configuration details.

## Example URL

```
http://localhost:8060/api/json/ncmreports/editCustomReport?apiKey=********&REPORTID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTID | long | No |  |

## Sample response (HTTP 200)

```json
{
    "isCompPolicy": true,
    "isCompRG": false,
    "reportName": "tets",
    "isCompRule": false,
    "reportOption": "Device",
    "compUnselectedDGMap": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group"
    },
    "nwUnselectedDevices": {},
    "compUnselectedDevices": {
        "310": "10.5.X.X",
        "3": "10.5.X.X",
        "4": "10.5.X.X",
        "302": "10.5.X.X",
        "303": "10.5.X.X",
        "304": "10.5.X.X",
        "602": "10.5.X.X",
        "305": "CiscoRouter140.manageenginge.com",
        "603": "10.5.X.X",
        "306": "10.5.X.X",
        "307": "10.5.X.X",
        "308": "10.5.X.X",
        "605": "10.5.X.X",
        "606": "10.5.X.X"
    },
    "nwUnselectedDG": [],
    "reportType": "compliance_report",
    "reportingOption": "ALL_RULES",
    "reportDesc": "dd",
    "nwSelectedDevices": {},
    "selectedCompPolicy": [
        "4",
        "3",
        "2",
        "1",
        "301"
    ],
    "compSelectedDevices": {
        "2": "10.5.X.X"
    },
    "devTypes": [
        {
            "name": "3Com 5500 Series Switch",
            "typeid": "128"
        },
        {
            "name": "3Com Switch",
            "typeid": "12"
        },
        {
            "name": "Adtran 800 Series Netvanta Router",
            "typeid": "123"
        },
... (1198 lines total)
```
