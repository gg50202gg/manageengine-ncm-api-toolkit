# Get the configuration diff details with previous version and baseline version — NCM REST API

- Category: Config
- Endpoint: getConfigFileVersionDiff
- Method: GET
- Path: /api/json/ncmconfig/getConfigFileVersionDiff
- Anchor: gettheconfigurationdiffdetailswithpreviousversionandbaselineversion
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#gettheconfigurationdiffdetailswithpreviousversionandbaselineversion

## Description

This API retrieves only the configuration diff summary for a specific version, comparing it with its baseline version and previous version. It is designed to provide only change-related information such as added, modified, and deleted counts.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getConfigFileVersionDiff?apiKey=********&versionId=619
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
    "baselineDiff": {
        "modifiedCount": "4",
        "RIGHT_RESOURCE_NAME": "10.10.X.X",
        "RIGHT_VERSION_NO": "Version 3",
        "LEFT_FILE_TYPE": "Running",
        "addedCount": "2",
        "LEFT_RESOURCE_NAME": "10.10.X.X",
        "LEFT_CONFIG_ID": "601",
        "RIGHT_CONFIG_ID": "603",
        "deltedCount": "1",
        "LEFT_VERSION_NO": "Version 1",
        "LEFT_CONFIG_TYPE": "VERSION",
        "RIGHT_CONFIG_TYPE": "VERSION",
        "RIGHT_FILE_TYPE": "Running"
    },
    "prevDiff": {
        "modifiedCount": "0",
        "RIGHT_RESOURCE_NAME": "10.10.X.X",
        "RIGHT_VERSION_NO": "Version 3",
        "LEFT_FILE_TYPE": "Running",
        "addedCount": "3",
        "LEFT_RESOURCE_NAME": "10.10.X.X",
        "LEFT_CONFIG_ID": "602",
        "RIGHT_CONFIG_ID": "603",
        "deltedCount": "0",
        "LEFT_VERSION_NO": "Version 2",
        "LEFT_CONFIG_TYPE": "VERSION",
        "RIGHT_CONFIG_TYPE": "VERSION",
        "RIGHT_FILE_TYPE": "Running"
    }
}
```
