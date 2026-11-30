# Get FV Discover Dash Wid Get Count — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulDiscoverDashWidgetCount
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount
- Anchor: getfvdiscoverdashwidgetcount
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdiscoverdashwidgetcount

## Description

Returns the count of newly discovered firmware vulnerabilities for a specified time duration. The response enables tracking how many vulnerabilities were identified within the given period.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDiscoverDashWidgetCount?apiKey=********&TIME_DURATION=1701043200,1701133200
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TIME_DURATION | String | No | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days" or start time(in epoch) , end time (in epoch) |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"VulCount":0}
```
