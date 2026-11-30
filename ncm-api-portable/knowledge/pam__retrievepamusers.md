# Retrieve PAM Users — NCM REST API

- Category: PAM
- Endpoint: getUsers
- Method: GET
- Path: /api/json/pam/getUsers
- Anchor: retrievepamusers
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#retrievepamusers

## Description

Retrieves users associated with device accounts from the PAM system

## Example URL

```
http://localhost:8060/api/json/pam/getUsers?apiKey=********&moid=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| moid | long | No | The unique identifier of the resource for which user accounts need to be fetched |
| dns_name | - | No | Hostname of the resource for which user accounts need to be fetched |

## Sample response (HTTP 200)

```json
{"user_names":["test", "test2"],"isSuccess":true}
```
