# Get FV Details — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulnDetails
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulnDetails
- Anchor: getfvdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdetails

## Description

Fetches firmware vulnerability details

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnDetails?apiKey=********&SEVERITY=critical,important
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| SEVERITY | - | No | Filter by severity: "critical", "important", "moderate", "low", or "all". Comma separated values. Example: critical,important or all |
| EXPLOIT | boolean | No | Filter by exploit presence: true or false |
| pageNo | int | No | Page number for paginated results. |
| viewsPerPage | int | No | Number of records per page |
| searchkey | - | No | Keyword search for CVE identifiers (e.g., CVE-2021-12345). |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "records": 10,
    "total_rec": 426,
    "details": [
        {
            "severity": "Critical",
            "summary": "JSA series devices or virtual machines with JSA software releases: 2013.2, 2014.1, 2014.2 and STRM series devices or virtual machines with STRM software releases: 2012.1, 2013.1, 2013.2",
            "devicecount": 2,
            "cveid": "CVE-2010-5298",
            "vulType": [
                "Denial Of Service"
            ],
            "truncateLinks": false,
            "basescore": 10,
            "exploit": false,
            "vulid": 1099,
            "url": [
                "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
                "https://supportportal.juniper.net/s/article/2014-08-Security-Bulletin-Juniper-Secure-Analytics-JSA-Security-Threat-Response-Manager-STRM-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
                "http://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20140605-openssl",
                "http://kb.juniper.net/InfoCenter/index?page=content&id=KB29195",
                "http://www.huawei.com/en/security/psirt/security-bulletins/security-advisories/hw-345106.htm",
                "https://nvd.nist.gov/vuln/detail/CVE-2010-5298"
            ]
        },
        {
            "severity": "Critical",
            "summary": "OpenSSL ECDSA nonce disclosure via cache side-channel attacks vulnerability.",
            "devicecount": 2,
            "cveid": "CVE-2014-0076",
            "vulType": [
                "Denial Of Service"
            ],
            "truncateLinks": false,
            "basescore": 10,
            "exploit": false,
            "vulid": 1843,
            "url": [
                "https://supportportal.juniper.net/s/article/2014-11-Security-Bulletin-CTPOS-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
                "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
                "http://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20140605-openssl",
                "http://www.huawei.com/en/security/psirt/security-bulletins/security-advisories/hw-345106.htm",
                "https://nvd.nist.gov/vuln/detail/CVE-2014-0076"
            ]
        },
        {
            "severity": "Critical",
            "summary": "OpenSSL does not properly restrict processing of ChangeCipherSpec messages aka the CCS Injection vulnerability.",
            "devicecount": 2,
            "cveid": "CVE-2014-0224",
            "vulType": [
                "Denial Of Service"
            ],
            "truncateLinks": false,
            "basescore": 10,
            "exploit": false,
            "vulid": 1849,
            "url": [
                "https://supportportal.juniper.net/s/article/2014-11-Security-Bulletin-CTPOS-Multiple-vulnerabilities-resolved-by-third-party-software-upgrades",
                "http://kb.juniper.net/InfoCenter/index?page=content&id=JSA10629",
... (196 lines total)
```
