# Get Configuration File Summary — NCM REST API

- Category: Config
- Endpoint: getConfigFileSummary
- Method: GET
- Path: /api/json/ncmconfig/getConfigFileSummary
- Anchor: getconfigurationfilesummary
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconfigurationfilesummary

## Description

This API retrieves detailed information about a specific configuration file, including the version number, file type (Running or Startup), configuration size, when it was captured, and who performed the backup. It provides a complete summary to help understand the context, source, and revision of the configuration.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getConfigFileSummary?apiKey=********&fileId=302&snapType=ConfigFile
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| fileId | long | yes | Id of the configuration file type.ie Id of running configuration file or startup configuration file or any custom configuration file |
| snapType | - | no | Determines whether snapshot details are included in the response. If snapType is set to ConfigFile, the response includes snapDetails, which contain widget and layout metadata used to display configuration summaries in the UI. If snapType is left empty, snapDetails are excluded, and only the core configuration summary data is returned. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "ConfigSize": "276.78 KB",
  "ChangedBy": "melab",
  "BackedupBy": "admin",
  "CapturedOn": "Nov 07, 2025 09:00 AM",
  "VersionNo": 5,
  "LabelName": "BASELINE",
  "FileFormat": "Text",
  "deviceId": 305,
  "yaxis": "Count",
  "Annotation": "New configuration obtained from device after scheduled backup execution",
  "BASE_LINE_VERSION": 621,
  "FileType": "Running",
  "ChangeType": 1,
  "dataset": [
    {
      "seriesname": "Authorized",
      "data": [
        [
          1762353473637,
          0
        ],
        [
          1762439873637,
          0
        ],
        [
          1762526273637,
          0
        ],
        [
          1762612673637,
          0
        ],
        [
          1762699073637,
          0
        ],
        [
          1762785473637,
          0
        ],
        [
          1762871873637,
          0
        ]
      ],
      "yaxiscolumnorder": [
        0
      ]
    },
    {
      "seriesname": "Unauthorized",
      "data": [
        [
          1762353473637,
          0
        ],
        [
          1762439873637,
... (91 lines total)
```
