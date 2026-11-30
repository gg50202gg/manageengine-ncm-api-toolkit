# Get Controller Details — NCM REST API

- Category: Controllers
- Endpoint: getControllerDetails
- Method: GET
- Path: /api/json/ncmcontrollers/getControllerDetails
- Anchor: getcontrollerdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollerdetails

## Description

Retrieves the details of specified controller. Including name, description, connection parameters, credentials etc

## Example URL

```
http://localhost:8060/api/json/ncmcontrollers/getControllerDetails?apiKey=********&controllerId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| controllerId | long | yes | An unique identifier of the controller on which the operation is performed ncmcontrollers/listControllers API can be used to check the Controller ID |

## Sample response (HTTP 200)

```json
{
    "controllerTemplate": "FORTI_MANAGER",
    "protocol": "https",
      "port": 8030,
    "credentials": {
        "passwd": "PASSWORD_CANT_BE_SHOWN_FOR_SECURITY_PURPOSE",
        "user": "manager"
    },
    "ipAddress": "1.1.1.1",
    "description": "Forti Manager Controller",
    "isSuccess": true
}
```
