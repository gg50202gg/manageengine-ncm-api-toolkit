# Get Configuration File Details — NCM REST API

- Category: Config
- Endpoint: getConfigFileDetails
- Method: GET
- Path: /api/json/ncmconfig/getConfigFileDetails
- Anchor: getconfigurationfiledetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconfigurationfiledetails

## Description

This API retrieves the complete details of a specific configuration version. It returns metadata such as who backed up the configuration, when it was captured, the configuration size, version number, and the full configuration content, making it useful for audits, compliance reviews, or manual inspection.
If a snapType value is provided, the response will additionally include snapDetails, which contains UI snapshot layout information used for rendering configuration details in the web interface. If snapType is left empty, the response will exclude snapDetails, providing only core configuration data.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getConfigFileDetails?apiKey=********&snapType=ConfigChange&versionId=619
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| versionId | long | yes | ID of the configuration version |
| NODIFF | boolean | No | Optional flag. Set to true to skip diff comparison results in response. |
| snapType | - | No | Determines whether snapDetails is included. Set to ConfigFile to include UI snapshot layout data. Leave empty to exclude it. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "VersionNo": 4,
  "VersionId": 619,
  "FileType": "Running",
  "FileFormat": "Text",
  "ConfigSize": "275.93 KB",
  "CapturedOn": "Nov 06, 2025 16:16 PM",
  "BackedupBy": "admin",
  "ChangedBy": "nfa",
  "Annotation": "Configuration backup taken before script execution",
  "LabelName": "No labels associated with this version",
  "HostName": "CiscoRouter140.manageengine.com",
  "fileId": 602,
  "ChangeType": 1,
  "BASE_LINE_VERSION": 621,
  "Running": 621,
  "Startup": 613,
  "Content": "file content here"
}
```
