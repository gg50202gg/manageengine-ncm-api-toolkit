# Add Configlet Group — NCM REST API

- Category: Configlets
- Endpoint: addConfigletGroup
- Method: POST
- Path: /api/json/ncmconfiglets/addConfigletGroup
- Anchor: addconfigletgroup
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#addconfigletgroup

## Description

Adds a new configlet group with name, description, and type. Helps categorize configlets for organized configuration management.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/addConfigletGroup?apiKey=********&group_name=Network%20Audit%20Groups&group_desc=Subgroup%20for%20network%20audit%20configlets&group_type=subgroup&selected_entity=[101,102]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| group_name | - | No | Name of the configlet group |
| group_desc | - | No | Comment on purpose or characteristics of the configlet group |
| group_type | - | yes | Specify the type of Configlet group to be created. 1. staticgroup — Use this option when creating a group consisting of Configlets. 2. subgroup — Use this option when creating a new Configlet group under an existing Configlet group. |
| selected_entity | JSONArray | yes | Params values can either be list of configlet Ids or list of configlet group Ids based on the group type. If group_type is "staticgroup" then "selected_entity" is list of configlets If group_type is "subgroup" then "selected_entity" is list of configlet group |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Configlet group added successfully",
  "isSuccess": true
}
```
