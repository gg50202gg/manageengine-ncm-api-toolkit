# Retrieve REST Object Details — NCM REST API

- Category: Configlets
- Endpoint: getMKeyObjectDetails
- Method: GET
- Path: /api/json/ncmconfiglets/getMKeyObjectDetails
- Anchor: retrieverestobjectdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#retrieverestobjectdetails

## Description

This API retrieves the configuration details of a specified object on the device.
For example, it can be used to fetch details of an address or similar configuration entity on the device.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/getMKeyObjectDetails?apiKey=********&resourceId=305&operationId=101&actionStr=View&apiURLParams={extraParam:value}
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | The identifier of the device on which the operation should be performed. |
| operationId | long | yes | The unique identifier of the REST Configlet being executed. operationId can be retrieved from getAllRESTOperations API |
| actionStr | String | yes | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions. List of actions can be checked in getAllRESTOperations API |
| mKey | String | No | The unique identifier (Managed Key) of the object on the device on which the operation is being performed. MKeys differ between vendors. Refer to the vendor’s API documentation, as well as the Configlet and action details, to determine the correct value. renderExecuteRESTAPI can be used to see the details about mKey for each action |
| apiURLParams | String | No | A stringified JSON object containing additional query parameters required by the API URL for the specified Configlet. renderExecuteRESTAPI contains the details about apiURLParams for each action. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "",
  "response": {
    "is_jumbo_enabled": false,
    "vlan_id": 2,
    "is_primary_vlan": false,
    "is_dhcp_server_enabled": false,
    "name": "test",
    "type": "VT_STATIC",
    "is_dsnoop_enabled": false,
    "uri": "/vlans/2",
    "is_voice_enabled": false,
    "status": "VS_PORT_BASED"
  },
  "isSuccess": true
}
```
