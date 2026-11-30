# NCM List Probes — NCM REST API

- Category: Enterprise
- Endpoint: listProbes
- Method: GET
- Path: /api/json/enterprise/listProbes
- Anchor: ncmlistprobes
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html#ncmlistprobes

## Description

This API is to list all the NCM probes details, and the probe's details configured in the central.(Note: This API is applicable only for central server)

## Example URL

```
https://localhost:8060/api/json/enterprise/listProbes?apiKey=***************
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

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
