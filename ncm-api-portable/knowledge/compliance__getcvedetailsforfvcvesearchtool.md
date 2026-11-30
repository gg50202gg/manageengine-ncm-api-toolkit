# Get Cve Details For FV Cve Search Tool — NCM REST API

- Category: Compliance
- Endpoint: getCveDetailsForFirmwareVulnerabilityCveSearchTool
- Method: GET
- Path: /api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool
- Anchor: getcvedetailsforfvcvesearchtool
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvedetailsforfvcvesearchtool

## Description

This API initiates a search process for detailed information about firmware vulnerabilities using specific criteria—such as CVE ID, vendor, OS type, or OS version.
Upon submitting a search request, the API processes the input and returns a status indicating completion. The actual search results are delivered asynchronously via a webhook, including affected versions and additional vulnerability details.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerabilityCveSearchTool?apiKey=********&CVE_ID=CVE-2010-5298
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CVE_ID | String | No | Unique CVE identifier to search |
| resourceId | long | No | Resource ID on which the operation was performed |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"isProcessCompleted":false}
```
