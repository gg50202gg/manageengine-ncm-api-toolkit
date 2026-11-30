# Request FV Data Update — NCM REST API

- Category: Compliance
- Endpoint: requestFirmVulDataUpdate
- Method: POST
- Path: /api/json/ncmcompliance/requestFirmVulDataUpdate
- Anchor: requestfvdataupdate
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#requestfvdataupdate

## Description

Allows users to request an update of vulnerability data for a particular vendor, OS type, and OS version that is not currently listed in Network Configuration Manager.The devices' OS information list will be sent to the Network Configuration Manager support team.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/requestFirmVulDataUpdate?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"msg":"Vulnerability Data Requested Successfully","isSuccess":true}
```
