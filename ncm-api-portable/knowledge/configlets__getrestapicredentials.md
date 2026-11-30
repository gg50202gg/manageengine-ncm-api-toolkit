# Get REST API Credentials — NCM REST API

- Category: Configlets
- Endpoint: getRestAPICredentials
- Method: POST
- Path: /api/json/ncmconfiglets/getRestAPICredentials
- Anchor: getrestapicredentials
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestapicredentials

## Description

(Deprecated)
This API returns REST API credential details for specific devices and retrieves REST API parameters used in REST template configurations. When used to fetch REST Template parameters, the response will exclude REST_PARAM_VALUES entry which are the actual credential values saved for particular devices.
Deprecation Notice:
This endpoint will be replaced by two new APIs:
getRestAPIParameters — to fetch parameters for a specific REST template.
getCredentials — to retrieve credential details.
As part of this change:
The HTTP method will be updated from POST to GET.
The only supported parameter will be restTemplateId.
This endpoint will be limited to returning details for a specific REST template.
Documentation will be updated once the new credential revamp is rolled out.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/getRestAPICredentials?apiKey=********&restTemplateId=101&isViewOnly=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceIds | JSONArray | yes | The list of resource (device) IDs for which REST API credentials are being fetched. |
| restTemplateId | long | No | The unique identifier of the REST template. Required when fetching parameters for a specific REST template. restTemplateId can be retrieved from getAllRESTTemplates API |
| isViewOnly | boolean | No | UI flag indicating the purpose of the API call: set to true when fetching parameters list for REST template details, and false when fetching credentials. |

## Sample response (HTTP 200)

```json
{
    "CHECK_REST_API": true,
    "REST_API_SUPPORTED": true,
    "PARAMS": [
        {
            "paramOrder": 1,
            "isUserInput": true,
            "default_Value": "1.1.1.1",
            "paramDisplayName": "Host / Domain",
            "dataType": "STRING",
            "paramName": "RemoteHost",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 2,
            "isUserInput": true,
            "default_Value": "HTTPS",
            "paramDisplayName": "Protocol",
            "dataType": "SWITCH",
            "options": [
                {
                    "value": "HTTP",
                    "key": "http"
                },
                {
                    "value": "HTTPS",
                    "key": "https"
                }
            ],
            "paramName": "protocol",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 4,
            "isUserInput": true,
            "default_Value": "",
            "paramDisplayName": "Username",
            "dataType": "STRING",
            "paramName": "username",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 5,
            "isUserInput": true,
            "default_Value": "",
            "paramDisplayName": "Password",
            "dataType": "PASSWORD",
            "paramName": "password",
            "type": "LOGIN_PARAM",
            "category": "VALUE"
        },
        {
            "paramOrder": 6,
            "isUserInput": true,
            "default_Value": "",
            "paramDisplayName": "Enable Password",
            "dataType": "PASSWORD",
... (100 lines total)
```
