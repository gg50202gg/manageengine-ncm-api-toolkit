# Get DashBoard Summary Mobile — NCM REST API

- Category: Dashboard
- Endpoint: getDashboardSummaryMobile
- Method: GET
- Path: /api/json/ncmdashboard/getDashboardSummaryMobile
- Anchor: getdashboardsummarymobile
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getdashboardsummarymobile

## Description

Gets mobile-friendly summary details for Backup Status, Device Type Overview, Compliance, EOL/EOS, Firmware Vulnerabilities, and Startup—Running Configuration Conflicts.

## Example URL

```
http://localhost:8060/api/json/ncmdashboard/getDashboardSummaryMobile?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "DetailSummary": [
    {
      "valcount": 2,
      "name": "Backup Status",
      "value": [
        {
          "actual": "NOTSTARTED",
          "count": 8,
          "actualTitle": "NOTSTARTED",
          "key": "NOTSTARTED"
        },
        {
          "actual": "FAILURE",
          "count": 7,
          "actualTitle": "FAILURE",
          "key": "FAILURE"
        }
      ],
      "key": "NCMBackupStateHolder__BACKUP_STATUS"
    },
    {
      "valcount": 13,
      "name": "Device Type",
      "value": [
        {
          "actual": "HPE Procurve Switc..",
          "count": 2,
          "actualTitle": "HPE Procurve Switch",
          "key": "HPE Procurve Switch"
        },
        {
          "actual": "PaloAlto Firewall",
          "count": 2,
          "actualTitle": "PaloAlto Firewall",
          "key": "PaloAlto Firewall"
        },
        {
          "actual": "FortiGate Firewall..",
          "count": 1,
          "actualTitle": "FortiGate Firewall Version 6",
          "key": "FortiGate Firewall Version 6"
        },
        {
          "actual": "Arista Data Center..",
          "count": 1,
          "actualTitle": "Arista Data Center Switch",
          "key": "Arista Data Center Switch"
        },
        {
          "actual": "Cisco Integrated S..",
          "count": 1,
          "actualTitle": "Cisco Integrated Services Router ISR",
          "key": "Cisco Integrated Services Router ISR"
        },
        {
          "actual": "FortiGate Firewall",
          "count": 1,
          "actualTitle": "FortiGate Firewall",
          "key": "FortiGate Firewall"
... (184 lines total)
```
