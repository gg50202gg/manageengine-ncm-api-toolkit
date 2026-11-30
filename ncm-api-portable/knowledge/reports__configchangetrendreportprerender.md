# Config Change Trend Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getConfigChangeTrendReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getConfigChangeTrendReportPreRender
- Anchor: configchangetrendreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangetrendreportprerender

## Description

Retrieves metadata and configuration details required for generating the Configuration Change Trend Report. The response provides information about available device groups, descriptions, report identifiers, export URLs (PDF), and relevant parameters for report generation.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getConfigChangeTrendReportPreRender?apiKey=********&DG_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab&DEVICE_GROUP_ID=",
    "CUSTOMIZE_DATA_VIEWNAME": "ConfigChangeTrendReport_RTab",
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
    "DG_DESCRIPTION": {
        "1": "ncm.default_devicegroup.description",
        "2": "ncm.ciscorouter_group.description",
        "4": "This device group contains all the backup failed devices",
        "5": "ncm.devicegroup.cisco.ios.desc",
        "6": "ncm.devicegroup.cisco.asa.desc",
        "305": "Cisco Only Group",
        "306": "Chennai Devices Group",
        "307": "Chennai DG"
    },
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
... (73 lines total)
```
