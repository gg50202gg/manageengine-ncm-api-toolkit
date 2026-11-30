# Get Controller Credential Fields — NCM REST API

- Category: Controllers
- Endpoint: getControllerCredentialFields
- Method: GET
- Path: /api/json/ncmcontrollers/getControllerCredentialFields
- Anchor: getcontrollercredentialfields
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollercredentialfields

## Description

This API is used to retrieve the credential fields for specified template. Each vendor have their own set of credentials. It provide details about the name of credential parameter along with its type, whether it is mandatory or not, if its a sensitive parameter or not.

## Example URL

```
http://localhost:8060/api/json/ncmcontrollers/getControllerCredentialFields?apiKey=********&controllerTemplate=FORTI_MANAGER
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| controllerTemplate | - | yes | An unique identifier of the controller template on which the operation is performed ncmcontrollers/getControllerTemplates API can be used to check the Template ID |

## Sample response (HTTP 200)

```json
{
    "credentialFields": [
        {
            "paramOrder": 1,
            "isUserInput": true,
            "paramDisplayName": "User ID",
            "isSensitive": false,
            "dataType": "STRING",
            "paramName": "user",
            "category": "VALUE",
            "required": true
        },
        {
            "paramOrder": 2,
            "isUserInput": true,
            "paramDisplayName": "Password",
            "isSensitive": true,
            "dataType": "PASSWORD",
            "paramName": "passwd",
            "category": "VALUE",
            "required": true
        }
    ]
}
```
