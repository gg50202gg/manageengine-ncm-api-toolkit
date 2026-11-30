# OPManager List Probes — NCM REST API

- Category: Enterprise
- Endpoint: listProbes
- Method: GET
- Path: /api/json/admin/listProbes
- Anchor: opmanagerlistprobes
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/enterprise.html#opmanagerlistprobes

## Description

This API is to list all the OPManager probes details, and the probe's details configured in the central.(Note: This API is applicable only for central server)

## Example URL

```
https://localhost:8060/api/json/admin/listProbes?apiKey=***************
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
