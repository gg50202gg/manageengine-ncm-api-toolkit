# Get Cve Grid Details For Search — NCM REST API

- Category: Compliance
- Endpoint: getCveGridDetailsForSearchTool
- Method: GET
- Path: /api/json/ncmcompliance/getCveGridDetailsForSearchTool
- Anchor: getcvegriddetailsforsearch
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvegriddetailsforsearch

## Description

Returns key details about matched CVEs including summary, severity, base score, affected products, vulnerability type, and external reference URLs, enabling efficient lookup and triage for vulnerability management.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getCveGridDetailsForSearchTool?apiKey=********&searchStr=CVE-2023-12345
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| searchStr | String | No | Keyword search string (CVE ID, summary, vendor, etc.) |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "LAST_UPDATED_DATE": "Aug 14, 2025 00:00:00",
    "SUMMARY": "Cisco IOS, IOS XE, Secure Firewall Adaptive Security Appliance, and Secure Firewall Threat Defense Software IKEv2 Denial of Service Vulnerabilities",
    "PUBLISHED_DATE": "Aug 14, 2025 00:00:00",
    "BASESCORE2": 8.6,
    "SEVERITYNAME": "Important",
    "VULTYPE": [
        "Denial Of Service"
    ],
    "URL": [
        "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asa-ftd-ios-dos-DOESHWHy"
    ],
    "isSuccess": true
}
```
