# Get Patch Tree Details — NCM REST API

- Category: Compliance
- Endpoint: getPatchTreeDetails
- Method: GET
- Path: /api/json/ncmcompliance/getPatchTreeDetails
- Anchor: getpatchtreedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpatchtreedetails

## Description

Returns details of vulnerabilities and corresponding available patches for a device firmware version, including patch tree relationships by resource, patch, vendor, and OS type.
For a given device/version, the response lists each vulnerability (CVE), the recommended patch version, associated vulnerability count, and severity, as well as summary information such as current device version and latest available patch.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getPatchTreeDetails?apiKey=********&id=45001&idType=resourceId&vendor=aruba&osType=arubaos-s switch
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| rsId | long | No | Resource id of the device |
| id | long | yes | Device Id |
| idType | - | yes | Must be either `resourceId` or `patchId` |
| vendor | - | No | Device Vendor Name |
| osType | - | No | Device OS Type |
| patchVersion | - | No | Remediation of vulnerability |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "product": "arubaos",
    "HOSTNAME": "172.1.1.1",
    "vendor": "aruba",
    "patches": {
        "45001": [
            {
                "VULN_COUNT": 4,
                "CVEID": "CVE-2022-23676",
                "patchVersion": "KB.16.11.0004",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1196680,
                "SEVERITY": 4
            },
            {
                "VULN_COUNT": 2,
                "CVEID": "CVE-2023-39268",
                "patchVersion": "KB.16.11.0007",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1208114,
                "SEVERITY": 4
            },
            {
                "VULN_COUNT": 4,
                "CVEID": "CVE-2022-23677",
                "patchVersion": "KB.16.11.0004",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1196712,
                "SEVERITY": 3
            },
            {
                "VULN_COUNT": 3,
                "CVEID": "CVE-2023-39266",
                "patchVersion": "KB.16.11.0006",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1208050,
                "SEVERITY": 2
            },
            {
                "VULN_COUNT": 1,
                "CVEID": "CVE-2023-39267",
                "patchVersion": "KB.16.11.0013",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1208082,
                "SEVERITY": 2
            },
            {
                "VULN_COUNT": 0,
                "CVEID": "CVE-2024-26303",
                "patchVersion": "KB.16.11.0016",
                "vendor": "aruba",
                "osType": "arubaos-s switch",
                "PATCH_ID": 1212540,
                "SEVERITY": 2
            }
... (65 lines total)
```
