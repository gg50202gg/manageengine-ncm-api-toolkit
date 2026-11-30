# Save Comment Val Cve Details — NCM REST API

- Category: Compliance
- Endpoint: saveCommentValCveDetails
- Method: POST
- Path: /api/json/ncmcompliance/saveCommentValCveDetails
- Anchor: savecommentvalcvedetails
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#savecommentvalcvedetails

## Description

Adds a user comment to a specific CVE record in the firmware vulnerability database. This API is used to annotate CVE entries with custom comments for tracking, notes, internal review, or operational documentation.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/saveCommentValCveDetails?apiKey=********&cveId=CVE-2021-23839&comment=Review%20required%20for%20this%20CVE
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| cveId | String | yes | Unique identifier of CVE |
| comment | String | yes | Comment text to save for the CVE. Max length: 500 characters. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"isSuccess":true}
```
