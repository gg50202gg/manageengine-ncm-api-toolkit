# Get Cve Details For FV — NCM REST API

- Category: Compliance
- Endpoint: getCveDetailsForFirmwareVulnerability
- Method: GET
- Path: /api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability
- Anchor: getcvedetailsforfv
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcvedetailsforfv

## Description

Retrieves comprehensive details for a specified CVE (Common Vulnerabilities and Exposures) ID related to firmware vulnerabilities.
The response includes summary, affected devices, vulnerability state, severity, score, update dates, comments, and reference URLs to aid vulnerability research and remediation tracking.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getCveDetailsForFirmwareVulnerability?apiKey=********&CVEID=CVE-2010-5298
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CVEID | String | No | Unique identifier of CVE |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "LAST_UPDATED_DATE": "Mar 28, 2015 02:50:00",
    "Vulnerable_devices_ID": 942,
    "SUMMARY": "JSA series devices or virtual machines with JSA software releases: 2013.2, 2014.1, 2014.2 and STRM series devices or virtual machines with STRM software releases: 2012.1, 2013.1, 2013.2",
    "CVEID": "CVE-2010-5298",
    "PUBLISHED_DATE": "Jun 06, 2014 05:40:00",
    "BASESCORE2": 10,
    "STATE": "Resolved",
    "SEVERITYNAME": "Critical",
    "COMMENT": "[NA]",
    "URL": [
        "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
        "https://supportportal.juniper.net/s/article/2014-08-Security-Bulletin-Juniper-Secure-Analytics-JSA-Security-Threat-Response-Manager-STRM-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
        "http://www.huawei.com/en/security/psirt/security-bulletins/security-advisories/hw-345106.htm",
        "http://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20140605-openssl",
        "http://kb.juniper.net/InfoCenter/index?page=content&id=KB29195",
        "https://nvd.nist.gov/vuln/detail/CVE-2010-5298"
    ],
    "isSuccess": true
}
```
