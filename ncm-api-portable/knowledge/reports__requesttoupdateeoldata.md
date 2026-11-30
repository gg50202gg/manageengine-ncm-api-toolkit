# Request To Update EOL Data — NCM REST API

- Category: Reports
- Endpoint: requestToUpdateEOLEOSData
- Method: POST
- Path: /api/json/ncmreports/requestToUpdateEOLEOSData
- Anchor: requesttoupdateeoldata
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#requesttoupdateeoldata

## Description

Raises a support ticket to NCM team with a list of Sysoid's and other device details for updating EOL/EOS data

## Example URL

```
http://localhost:8060/api/json/ncmreports/requestToUpdateEOLEOSData?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"msg":"Request sent successfully.","isSuccess":true}
```
