# Get Configuration File Types — NCM REST API

- Category: Device
- Endpoint: getConfigFileTypes
- Method: GET
- Path: /api/json/ncmdevice/getConfigFileTypes
- Anchor: getconfigurationfiletypes
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getconfigurationfiletypes

## Description

This API is used to retrieve the list of available configuration file types for a specified device. The resulting file types can be utilized as filters when calling the getConfigContents API to view specific configuration categories.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getConfigFileTypes?apiKey=********&RESOURCEID=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | long | yes | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"CONFIGFILETYPE":["Startup","Running","Vlan"]}
```
