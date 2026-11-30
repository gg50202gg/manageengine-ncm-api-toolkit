# Get Vendor Based EOL Grid Data — NCM REST API

- Category: EOL
- Endpoint: getVendorBasedEolGridData
- Method: GET
- Path: /api/json/ncmeol/getVendorBasedEolGridData
- Anchor: getvendorbasedeolgriddata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#getvendorbasedeolgriddata

## Description

Retrieves the vendor-based EOL grid data.

## Example URL

```
http://localhost:8060/api/json/ncmeol/getVendorBasedEolGridData?apiKey=********&DG_ID=1&vendor=Arista&eolStatus=EXPIRED&eolMatchType=MODEL
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| vendor | - | yes | Specifies the vendor name used to retrieve vendor-specific EOL details. |
| eolStatus | - | yes | Specifies the EOL status used to filter vendor-specific EOL records. |
| DG_ID | long | yes | Specifies the device group ID used to retrieve vendor-based EOL details for the selected device group. |
| eolFilters | JSONObject | No | Specifies the EOL filter criteria used to retrieve vendor-based EOL details. |
| eolMatchType | - | yes | Specifies the matching type used to filter EOL records based on the selected criteria. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "rows": [
        {
            "ReplacementProduct": "NA",
            "LastDateOfSupport": "31-DEC-2022",
            "SecurityVulnerabilitySupport": "08-DEC-2020",
            "Vendor": "Cisco",
            "EndOfSale": "09-DEC-2017",
            "RoutineFailureAnalysis": "09-DEC-2018",
            "Series": "C2951",
            "ServiceContractRenewal": "09-MAR-2022",
            "DeviceTemplate": "Cisco IOS Router",
            "Model": "CISCO2951/K9",
            "ExternalAnnouncement": "09-SEP-2016",
            "SoftwareMaintenance": "09-DEC-2020",
            "IpAddress": "10.5.X.X",
            "id": "1208",
            "HostName": "ncm-tools",
            "ServiceContractAttach": "09-DEC-2018"
        }
    ],
    "isSuccess": true
}
```
