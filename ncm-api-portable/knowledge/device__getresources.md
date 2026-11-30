# Get Resources — NCM REST API

- Category: Device
- Endpoint: getResources
- Method: GET
- Path: /api/json/ncmdevice/getResources
- Anchor: getresources
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getresources

## Description

This API retrieves a list of hostnames and resource IDs for all devices associated with the user.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getResources?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "RESOURCES": [
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 603
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 1
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 2
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 3
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 309
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 4
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 307
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 310
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 308
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 306
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 604
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 605
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 302
        },
        {
            "RESOURCENAME": "10.5.X.X",
            "RESOURCEID": 304
        },
        {
            "RESOURCENAME": "10.5.X.X",
... (76 lines total)
```
