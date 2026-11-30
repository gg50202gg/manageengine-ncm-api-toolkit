# Get only the config version details — NCM REST API

- Category: Config
- Endpoint: getConfigVersionDetailsOnly
- Method: GET
- Path: /api/json/ncmconfig/getConfigVersionDetailsOnly
- Anchor: getonlytheconfigversiondetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getonlytheconfigversiondetails

## Description

This API retrieves the current metadata of a configuration version for the Edit Config Properties screen and pre-populates the form fields with the existing values, including Annotation and ChangedBy, before the user updates them.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getConfigVersionDetailsOnly?apiKey=********&versionId=619
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| versionId | long | yes | ID of the configuration version |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "ConfigSize": "1.01 KB",
    "ChangedBy": "Not Available",
    "BackedupBy": "admin",
    "CapturedOn": "Nov 11, 2026 15:00 PM",
    "VersionNo": 1,
    "LabelName": "BASELINE",
    "FileFormat": "Text",
    "Annotation": "Configuration stored as a result of manual backup operation.",
    "BASE_LINE_VERSION": 2,
    "versionId": 2,
    "FileType": "Running",
    "ChangeType": 0,
    "Running": 2,
    "Startup": 1,
    "HostName": "10.10.X.X",
    "fileId": 2,
    "BaseLine": 1
}
```
