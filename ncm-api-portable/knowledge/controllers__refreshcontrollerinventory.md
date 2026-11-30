# Refresh Controller Inventory — NCM REST API

- Category: Controllers
- Endpoint: refreshControllerInventory
- Method: POST
- Path: /api/json/ncmcontrollers/refreshControllerInventory
- Anchor: refreshcontrollerinventory
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#refreshcontrollerinventory

## Description

This API is used to fetch all the devices from the controller and add them to NCM.

## Example URL

```
http://localhost:8060/api/json/ncmcontrollers/refreshControllerInventory?apiKey=********&controllerId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| controllerId | long | yes | An unique identifier of the controller on which the operation is performed ncmcontrollers/listControllers API can be used to check the Controller ID |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "The selected operation is in progress, please check after sometime",
    "isSuccess": true
}
```
