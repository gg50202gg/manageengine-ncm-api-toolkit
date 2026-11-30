# Get Configuration Contents — NCM REST API

- Category: Device
- Endpoint: getConfigContents
- Method: GET
- Path: /api/json/ncmdevice/getConfigContents
- Anchor: getconfigurationcontents
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getconfigurationcontents

## Description

This API is designed to fetch essential information about configurations that have been backed up on a device. For each configuration, the API provides details such as the configuration version ID, annotation (description of the backup event), timestamp of when the backup occurred, whether the version is a baseline, version number, and the user who made the change.
The API filters results based on the specified configuration file type - such as Draft, Startup, Running, VLAN, or Interface using the FileType parameter. This helps users focus on a particular category of configurations and provides relevant inputs for comparing two configurations and obtaining differences using the getConflictDiffdetails API.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getConfigContents?apiKey=********&RESOURCEID=305&FileType="Running"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | long | yes | Resource id of the device |
| FileType | - | yes | File Type - The value can be Draft, Startup, Running, VLAN, Interface, or other supported types. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "CONFIGS": [
        {
            "VERSION_ID": 4,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 13:04 PM",
            "IS_BASELINE": false,
            "VERSION_NO": "Version 4",
            "CHANGED_BY": "Not Available"
        },
        {
            "VERSION_ID": 3,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 13:03 PM",
            "IS_BASELINE": false,
            "VERSION_NO": "Version 3",
            "CHANGED_BY": "Not Available"
        },
        {
            "VERSION_ID": 2,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 12:58 PM",
            "IS_BASELINE": false,
            "VERSION_NO": "Version 2",
            "CHANGED_BY": "Not Available"
        },
        {
            "VERSION_ID": 1,
            "ANNOTATION": "Configuration stored as a result of manual backup operation.",
            "TIMESTAMP": "Oct 31, 2025 12:43 PM",
            "IS_BASELINE": true,
            "VERSION_NO": "Version 1",
            "CHANGED_BY": "Not Available"
        }
    ]
}
```
