# Delete Controller — NCM REST API

- Category: Controllers
- Endpoint: deleteController
- Method: POST
- Path: /api/json/ncmcontrollers/deleteController
- Anchor: deletecontroller
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#deletecontroller

## Description

This API is used to delete the specified controller

## Example URL

```
http://localhost:8060/api/json/ncmcontrollers/deleteController?apiKey=********&controllerId=10
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| controllerId | long | yes | An unique identifier of the controller on which the operation is performed. ncmcontrollers/listControllers API can be used to check the Controller ID. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Deleted Successfully","isSuccess":true}
```
