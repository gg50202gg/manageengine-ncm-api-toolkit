# NCM REST API — Dashboard

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html （3 個 API）

## 目錄

- [Get DashBoard Summary Mobile](#getdashboardsummarymobile) — `GET /api/json/ncmdashboard/getDashboardSummaryMobile`
- [Get Configuration Conflict Status](#getconfigurationconflictstatus) — `GET /api/json/ncmdashboard/getConfigConflictStatus`
- [Get Compliance Status](#getcompliancestatus) — `GET /api/json/ncmdashboard/getComplianceStatus`

<a id="getdashboardsummarymobile"></a>
## Get DashBoard Summary Mobile

- **Endpoint**: `getDashboardSummaryMobile`
- **Method**: `GET`
- **Path**: `/api/json/ncmdashboard/getDashboardSummaryMobile`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getdashboardsummarymobile

Gets mobile-friendly summary details for Backup Status, Device Type Overview, Compliance, EOL/EOS, Firmware Vulnerabilities, and Startup—Running Configuration Conflicts.

**範例 URL**

```
http://localhost:8060/api/json/ncmdashboard/getDashboardSummaryMobile?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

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
... (截斷，完整共 184 行，見 ncm-api-full.json)
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getconfigurationconflictstatus"></a>
## Get Configuration Conflict Status

- **Endpoint**: `getConfigConflictStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmdashboard/getConfigConflictStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getconfigurationconflictstatus

This API provides the current Startup—Running configuration conflict status across all devices. It returns the number of devices that have configuration conflicts, the number without conflicts, and the number that have not yet been backed up. The response also includes label and color data typically used for dashboard visualization, making it useful for both analytics and UI reporting.

**範例 URL**

```
http://localhost:8060/api/json/ncmdashboard/getConfigConflictStatus?apiKey=********&DG_ID=102&CUSTOMIZE_DATA_VIEWNAME="DetailView"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | ID of the device group | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | View name of the report | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Percentage": "false",
    "Conflict": 0,
    "ConflictNA": 12,
    "Color": [
        "#FA5B5A",
        "#46BB7D",
        "#FAAD5A"
    ],
    "Label": "Number of Devices",
    "Data": [
        [
            "Devices with Startup-Running conflict",
            0,
            "#FA5B5A"
        ],
        [
            "Devices without Startup-Running conflict",
            3,
            "#46BB7D"
        ],
        [
            "Not Backed Up",
            12,
            "#FAAD5A"
        ]
    ],
    "Unchanged": 3
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcompliancestatus"></a>
## Get Compliance Status

- **Endpoint**: `getComplianceStatus`
- **Method**: `GET`
- **Path**: `/api/json/ncmdashboard/getComplianceStatus`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getcompliancestatus

Returns compliant, violation and not available data for the given rule group along with color code details which is used in compliance report chart

**範例 URL**

```
http://localhost:8060/api/json/ncmdashboard/getComplianceStatus?apiKey=********&DG_ID=102&CUSTOMIZE_DATA_VIEWNAME="DetailView"
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| DG_ID | Identifier of the device group | long | - | yes |
| CUSTOMIZE_DATA_VIEWNAME | View name of the report | String | - | No |
| ncmProbeId / eeProbeID | For NCM Probe Id :<br>ncmProbeId = <NAME>View Details<br>For OpManager Probe Id :<br>eeProbeId = <probeId>View Details<br>The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server.<br>Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. | String | - | No |

**範例回應** (HTTP 200)

```json
{
    "Violation": 1,
    "Percentage": "false",
    "Comp_Data_Not_Available": 1,
    "Color": [
        "#46BB7D",
        "#FA5B5A",
        "#FAAD5A"
    ],
    "Label": "Number of Devices",
    "Data": [
        [
            "Compliant",
            0,
            "#46BB7D"
        ],
        [
            "Violation",
            1,
            "#FA5B5A"
        ],
        [
            "Data Not Available",
            1,
            "#FAAD5A"
        ]
    ],
    "Compliant": 0
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
