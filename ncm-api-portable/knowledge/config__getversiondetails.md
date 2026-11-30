# Get Version Details — NCM REST API

- Category: Config
- Endpoint: getVersionDetails
- Method: GET
- Path: /api/json/ncmconfig/getVersionDetails
- Anchor: getversiondetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getversiondetails

## Description

Retrieves detailed information about one or more configuration versions of a device. Each version includes metadata such as annotation, timestamp, change type and the user who made the changes, helping track and manage device configuration history

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getVersionDetails?apiKey=********&VERSIONS=[622,616]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VERSION | long | No | Single version number to fetch details for a specific configuration version. |
| VERSIONS | JSONArray | No | Array of version numbers to fetch details for multiple configuration versions at once. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "versions": [
    {
      "CHANGE_TYPE": 1,
      "versionId": 622,
      "ANNOTATION": "New configuration obtained from device after scheduled backup execution",
      "TIMESTAMP": "Nov 07, 2025 09:00 AM",
      "RESOURCENAME": "10.5.x.x",
      "IS_BASELINE": true,
      "VERSION_NO": 15,
      "FILE_TYPE": "Vlan",
      "RESOURCEID": 305,
      "CHANGED_BY": "Not Available"
    },
    {
      "CHANGE_TYPE": 1,
      "versionId": 616,
      "ANNOTATION": "Configuration stored as a result of manual backup operation.",
      "TIMESTAMP": "Nov 06, 2025 11:45 AM",
      "RESOURCENAME": "10.5.x.x",
      "IS_BASELINE": false,
      "VERSION_NO": 11,
      "FILE_TYPE": "Vlan",
      "RESOURCEID": 305,
      "CHANGED_BY": "Not Available"
    }
  ]
}
```
