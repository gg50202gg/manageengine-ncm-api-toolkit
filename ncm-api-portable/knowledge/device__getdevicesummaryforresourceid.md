# Get Device Summary For ResourceID — NCM REST API

- Category: Device
- Endpoint: getDevSummaryforResId
- Method: GET
- Path: /api/json/ncmdevice/getDevSummaryforResId
- Anchor: getdevicesummaryforresourceid
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicesummaryforresourceid

## Description

Provides the details of Backup Status, Compliance Status, EOL Status and Configuration Details of a specific device.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getDevSummaryforResId?RESOURCEID=305&apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | long | yes | Resource id of the device |
| HOSTNAME | - | yes | Host Name of the device |
| IPADDRESS | - | yes | IPAddress of the device - When updating the IP address of an existing device, ensure that the new IP address does not already exist in NCM. Or else it If you need to switch IP addresses between two devices (A and B), use a temporary IP address (C) to swap them safely. |
| OSVERSION | - | yes | OS Version |
| OSTYPE | - | yes | OS Type |
| MODEL | - | yes | Model |
| SERIES | - | yes | Series |
| SYSTEMDESCRIPTION | - | yes | System Description |
| SYSTEMLOCATION | - | yes | System Location |
| SYSTEMCONTACT | - | yes | System Contact |
| COLUMNNAME1 | - | yes | Custom Column Name 1 |
| COLUMNNAME2 | - | yes | Custom Column Name 2 |
| COLUMNNAME3 | - | yes | Custom Column Name 3 |
| OLD_TEMPLATE_NAME | - | yes | Old Device Template Name - This value can be obtained from the "templateName" field in the "DeviceTemplates" array within the response of the devSummary API for the corresponding device. |
| NEW_TEMPLATE_NAME | - | yes | New Device Template Name - This value can be obtained from the "templateName" field in the "DeviceTemplates" array within the response of the devSummary API for the corresponding device. |

## Sample response (HTTP 200)

```json
{
    "WarningCount": 1,
    "CritcalCount": 16,
    "ENDOFSALEDATE": "09-Dec-2017",
    "baseRunninConflict": {
        "conflict": false
    },
    "SuccessCount": 31,
    "StartupBaseline": {
        "image": "None",
        "versionId": 613,
        "versionNo": 2
    },
    "RunningBaseline": {
        "image": "None",
        "versionId": 621,
        "versionNo": 5
    },
    "startupRunninConflict": {
        "conflict": true
    },
    "ENDOFSUPPORTDATE": "31-Dec-2022",
    "MajorCount": 23,
    "Running": {
        "image": "Version 5",
        "versionId": 621,
        "versionNo": 5
    },
    "Startup": {
        "image": "Version 2",
        "versionId": 613,
        "versionNo": 2
    },
    "BackupStatus": "FAILURE"
}
```
