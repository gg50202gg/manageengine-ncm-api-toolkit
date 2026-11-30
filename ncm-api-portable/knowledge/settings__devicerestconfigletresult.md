# Device REST Configlet Result — NCM REST API

- Category: Settings
- Endpoint: NCMPopulateRestConfigletExecDetails
- Method: GET
- Path: /api/json/ncmsettings/NCMPopulateRestConfigletExecDetails
- Anchor: devicerestconfigletresult
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#devicerestconfigletresult

## Description

This API is used to fetch the detailed result of any rest configlet that has been executed

## Example URL

```
http://localhost:8060/api/json/ncmsettings/NCMPopulateRestConfigletExecDetails?apiKey=********&resourceId=1&executionId=1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | Unique identifier of the device for which the configlet execution result needs to be retrieved. |
| executionId | long | yes | Unique identifier of the execution whose result needs to be retrieved. Please use the ncmconfiglets/getRESTConfigletHistory API to get the list of execution id. |

## Sample response (HTTP 200)

```json
{
  "Status": "SUCCESS",
  "Action": "Add",
  "OperationName": "IP Prefix List",
  "ResourceName": "2.2.2.2",
  "postJSONData": {
    "ip_prefix_list": "test",
    "seqno": "1.1.1.1",
    "prefix": "1.1.1.1",
    "filterType": "deny"
  },
  "InvokedOn": "Nov 20, 2025 12:46 PM",
  "OPERATIONID": 36,
  "BackupEnabled": true,
  "ApiUrl": "command-api",
  "RequestType": "POST",
  "pdfUrl": "&CUSTOMIZE_DATA_VIEWNAME=RestApiCustomTemplateResultView&EXECUTION_ID=1&RESOURCE_ID=1",
  "restConfigletDetails": {
    "executionDetails": {
      "parameterGroups": [
        {
          "groupName": "Basic",
          "paramGroupId": 91,
          "showHeader": false,
          "paramGroupOrder": 1,
          "paramList": [
            {
              "paramOrder": 1,
              "dataType": "STRING",
              "paramLevel": 1,
              "paramName": "ip_prefix_list",
              "required": true,
              "loadui": true,
              "paramType": "JSON_PARAM",
              "help": "Prefix list name.",
              "isUserInput": true,
              "readonly": false,
              "paramDisplayName": "Prefix List Name",
              "paramId": 614,
              "category": "VALUE"
            },
            {
              "paramOrder": 2,
              "dataType": "STRING",
              "paramLevel": 1,
              "paramName": "seqno",
              "required": true,
              "loadui": true,
              "paramType": "JSON_PARAM",
              "help": "Unique sequence number",
              "isUserInput": true,
              "readonly": false,
              "paramDisplayName": "Sequence",
              "paramId": 615,
              "category": "VALUE"
            },
            {
              "paramOrder": 3,
              "defaultValue": "permit",
              "dataType": "SWITCH",
... (143 lines total)
```
