# Configure Password Manager — NCM REST API

- Category: PAM
- Endpoint: configure
- Method: POST
- Path: /api/json/pam/configure
- Anchor: configurepasswordmanager
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#configurepasswordmanager

## Description

Configures or updates PAM integration settings in NCM

## Example URL

```
http://localhost:8060/api/json/pam/configure?apiKey=********&protocol=https&server_name=pam-1234&server_port=8282&enabled=true&auth_token=********&app_server_name=NetworkConfigurationManager&service_name=PAM360
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| protocol | - | yes | Protocol used for PAM connection. Use https for secure communication |
| server_name | - | yes | Hostname or IP address of the PAM server |
| server_port | - | yes | Port number used to connect to the PAM server |
| enabled | boolean | yes | Indicates whether PAM integration is enabled |
| auth_token | - | yes | Authentication token used to authorize requests to the PAM server |
| app_server_name | - | yes | Unique name used to map NCM with the PAM360 service. Identifies the ITOM application in PAM360. |
| service_name | - | yes | Name of the password manager to be configured |

## Sample response (HTTP 200)

```json
{"test_connection":true,"statusMsg":"PAM360 settings configured successfully","connection_msg":"Verification success, Now you can proceed further.","isSuccess":true}
```
