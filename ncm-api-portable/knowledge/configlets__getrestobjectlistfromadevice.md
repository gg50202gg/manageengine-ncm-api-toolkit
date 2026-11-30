# Get REST Object List from a device — NCM REST API

- Category: Configlets
- Endpoint: getMKeyObjectList
- Method: POST
- Path: /api/json/ncmconfiglets/getMKeyObjectList
- Anchor: getrestobjectlistfromadevice
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getrestobjectlistfromadevice

## Description

This API functions similarly to the execAPI API but is designed specifically for Configlet actions where the device response returns a list of objects.
It is equivalent to performing the “View All” operation from the UI and is always used to retrieve object lists from the device.
This API should be used only for actions categorized as LIST.
In NCM, each such action has a predefined grid ID, and the returned data is formatted accordingly.
The response also includes grid column details to support proper rendering in the UI.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/getMKeyObjectList?apiKey=********&resourceId=305&operationId=15&action=List&postJSONData={extraParam:value}
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | The identifier of the device on which the operation should be performed. |
| operationId | long | yes | The unique identifier of the REST Configlet being executed. operationId can be retrieved from getAllRESTOperations API |
| action | String | yes | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions. List of actions can be checked in getAllRESTOperations API |
| postJSONData | String | No | The JSON body that will be sent in the API request to the device. Use the renderExecuteRESTAPI API to fetch details about the required body parameters. |

## Sample response (HTTP 200)

```json
{
    "grid_id": "arista_ip_prefix_list",
    "colModelList": [
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.prefixListName",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": false,
            "name": "ip_prefix_list",
            "index": "ip_prefix_list",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.sequenceNo",
            "classes": "pointer",
            "searchtype": "",
            "hidedlg": true,
            "name": "seqno",
            "index": "seqno",
            "sortable": ""
        },
        {
            "formatter": "formatFortiOSPolicyAction",
            "search": "",
            "hidden": false,
            "displayName": "reportfilter.filtertype",
            "classes": "pointer",
            "searchtype": "",
            "name": "filterType",
            "index": "filterType",
            "sortable": ""
        },
        {
            "formatter": "",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.ipAddressPrefix",
            "classes": "pointer",
            "searchtype": "",
            "name": "prefix",
            "index": "prefix",
            "sortable": ""
        },
        {
            "formatter": "formatCheckUndefinedHiphen",
            "search": "",
            "hidden": false,
            "displayName": "ncm.columnname.minPrefixLength",
            "classes": "pointer",
            "searchtype": "",
            "name": "ge",
            "index": "ge",
            "sortable": ""
        },
... (114 lines total)
```
