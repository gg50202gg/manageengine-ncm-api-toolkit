# Add Edit Controller — NCM REST API

- Category: Controllers
- Endpoint: addEditController
- Method: POST
- Path: /api/json/ncmcontrollers/addEditController
- Anchor: addeditcontroller
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#addeditcontroller

## Description

This API is used to add a new controller or edit an existing one.

## Example URL

```
http://localhost:8060/api/json/ncmcontrollers/addEditController?apiKey=********&controllerId=10&isEdit=true&protocol=https&ipAddress=192.168.1.100&port=443&controllerTemplate=FORTI_MANAGER&credentialMap=[{name:username,value:admin},{name:password,value:fortiSecret}]&description=Forti%20Manager%20Controller%20edit
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| controllerId | long | No | An unique identifier of the controller that is being edited. This parameter is used only while editing the controller and must be skipped while adding a new controller. ncmcontrollers/listControllers API can be used to check the Controller ID |
| isEdit | boolean | No | A boolean parameter to mention whether the operation being performed is an add operation or edit operation |
| protocol | - | No | Specifies the protocol that will be used to communicate with the controller. Allowed values are http and https |
| ipAddress | - | yes | IP Address or Hostname of the Controller |
| port | int | No | Specifies any specific port on which the controller can be connected. |
| controllerTemplate | - | yes | Template of the controller which specifies the Vendor and also helps NCM determine the process to login and communicate with the controller. At the time of this documentation, NCM supports 2 controllers (Arista CVP and Forti Manager) |
| credentialMap | JSONArray | yes | A JSON Array of JSON Object with credential details. Each object in the array will contains the name and value of the credential parameter |
| description | - | No | A short Description for the Controller |

## Sample response (HTTP 200)

```json
{"statusMsg":"Device Added Successfully","isSuccess":true}
```
