# Get Controller Templates — NCM REST API

- Category: Controllers
- Endpoint: getControllerTemplates
- Method: GET
- Path: /api/json/ncmcontrollers/getControllerTemplates
- Anchor: getcontrollertemplates
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollertemplates

## Description

This API retrieves all the supported Controller Templates

## Example URL

```
http://localhost:8060/api/json/ncmcontrollers/getControllerTemplates?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "controllerTemplates": [
        {
            "displayName": "Arista CVP",
            "name": "ARISTA_CVP"
        },
        {
            "displayName": "Forti Manager",
            "name": "FORTI_MANAGER"
        }
    ]
}
```
