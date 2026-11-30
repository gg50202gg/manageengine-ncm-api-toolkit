# Get Password Manager Settings — NCM REST API

- Category: PAM
- Endpoint: getSettings
- Method: GET
- Path: /api/json/pam/getSettings
- Anchor: getpasswordmanagersettings
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#getpasswordmanagersettings

## Description

Retrieves the current PAM integration settings from NCM

## Example URL

```
http://localhost:8060/api/json/pam/getSettings?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
  "PAM_CONFIGURED_SUCCESS": {
    "server_name": "test-123",
    "service_name": "PAM360",
    "itom_host": "10.5.X.X",
    "itom_port": "8061",
    "protocol": "https",
    "server_port": 8282,
    "pamConfigured": true,
    "enabled": true,
    "app_connection_status": true,
    "last_connection_status": true,
    "last_connection_message": "Verification success, Now you can proceed further.",
    "pamTokenGenerated": true,
    "auth_token": "not_to_display",
    "app_server_name": "TestNew",
    "additional_details": [
      {
        "key": "auth_token",
        "value": "not_to_display",
        "is_secured": true
      },
      {
        "key": "app_server_name",
        "value": "TestNew",
        "is_secured": false
      }
    ],
    "isSuccess": true
  },

  "PAM_CONFIGURED_CONNECTION_FAILED": {
    "server_name": "test-123",
    "service_name": "PAM360",
    "itom_host": "10.5.X.X",
    "itom_port": "8061",
    "protocol": "https",
    "server_port": 8282,
    "pamConfigured": true,
    "enabled": true,
    "app_connection_status": true,
    "last_connection_status": false,
    "last_connection_message": "Sync failed. Please check the provided data are correct.",
    "app_connection_message": "Application server name has been mapped incorrectly, preventing password retrieval.",
    "pamTokenGenerated": true,
    "auth_token": "not_to_display",
    "app_server_name": "TestNCM",
    "additional_details": [
      {
        "key": "auth_token",
        "value": "not_to_display",
        "is_secured": true
      },
      {
        "key": "app_server_name",
        "value": "TestNCM",
        "is_secured": false
      }
    ],
    "isSuccess": true
... (62 lines total)
```
