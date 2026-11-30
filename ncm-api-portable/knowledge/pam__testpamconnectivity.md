# Test PAM Connectivity — NCM REST API

- Category: PAM
- Endpoint: test
- Method: POST
- Path: /api/json/pam/test
- Anchor: testpamconnectivity
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#testpamconnectivity

## Description

Tests the connectivity between NCM and PAM to verify integration settings.

## Example URL

```
http://localhost:8060/api/json/pam/test?apiKey=********&test_existing=false&service_name=PAM360&server_name=pam-1234&server_port=8282
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| test_existing | boolean | No | Tests existing PAM configuration if true; otherwise tests new/modified configurations |
| service_name | - | No | Name of the password manager configured |
| server_name | - | No | Hostname or IP address of the PAM server |
| server_port | - | No | Port number used to connect to the PAM server |
| auth_token | - | No | Authentication token used to authorize requests to the PAM server |

## Sample response (HTTP 200)

```json
{"statusMsg":"Verification success, Now you can proceed further.","isSuccess":true}
```
