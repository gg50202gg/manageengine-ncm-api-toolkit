# NCM REST API — Enterprise

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html （2 個 API）

## 目錄

- [OPManager List Probes](#opmanagerlistprobes) — `GET /api/json/admin/listProbes`
- [NCM List Probes](#ncmlistprobes) — `GET /api/json/enterprise/listProbes`

<a id="opmanagerlistprobes"></a>
## OPManager List Probes

- **Endpoint**: `listProbes`
- **Method**: `GET`
- **Path**: `/api/json/admin/listProbes`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html#opmanagerlistprobes

This API is to list all the OPManager probes details, and the probe's details configured in the central.(Note: This API is applicable only for central server)

**範例 URL**

```
https://localhost:8060/api/json/admin/listProbes?apiKey=***************
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
[
  {
    "DISPLAYNAME": "Demo_1",
    "STATUS": false,
    "PROBEID": "20000000001",
    "ISWINDOWS": true,
    "IPADDRESS": "",
    "SITEID": "2",
    "TIMEZONE": "Asia/Calcutta",
    "NAME": "Demo_3"
  },
  {
    "DISPLAYNAME": "Demo_2",
    "STATUS": true,
    "PROBEID": "30000000001",
    "ISWINDOWS": true,
    "IPADDRESS": "",
    "SITEID": "301",
    "TIMEZONE": "Asia/Calcutta",
    "NAME": "Demo_2"
  }
]
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="ncmlistprobes"></a>
## NCM List Probes

- **Endpoint**: `listProbes`
- **Method**: `GET`
- **Path**: `/api/json/enterprise/listProbes`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html#ncmlistprobes

This API is to list all the NCM probes details, and the probe's details configured in the central.(Note: This API is applicable only for central server)

**範例 URL**

```
https://localhost:8060/api/json/enterprise/listProbes?apiKey=***************
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
[
    {
        "DISPLAYNAME": "Demo_1",
        "STATUS": true,
        "PROBEID": "10000000001",
        "ISWINDOWS": true,
        "IPADDRESS": "",
        "SITEID": "1",
        "TIMEZONE": "Asia/Calcutta",
        "STATUSINT": 1,
        "NAME": "Demo_1"
    }
]
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
