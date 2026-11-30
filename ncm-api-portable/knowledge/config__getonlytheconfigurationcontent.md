# Get only the configuration content — NCM REST API

- Category: Config
- Endpoint: getConfigFileContentOnly
- Method: GET
- Path: /api/json/ncmconfig/getConfigFileContentOnly
- Anchor: getonlytheconfigurationcontent
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getonlytheconfigurationcontent

## Description

When trying to upload a configuration via label, this API is used to fetch the actual configuration content of the selected label in read-only mode so the user can preview what will be uploaded before confirming.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getConfigFileContentOnly?apiKey=********&versionId=619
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
    "Content": "file content here",
    "FileFormat": "Text"
}
```
