# Edit Configlet Group — NCM REST API

- Category: Configlets
- Endpoint: editConfigletGroup
- Method: POST
- Path: /api/json/ncmconfiglets/editConfigletGroup
- Anchor: editconfigletgroup
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#editconfigletgroup

## Description

Updates details of an existing configlet group

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/editConfigletGroup?apiKey=********&group_id=1&group_name=Updated%20SNMP%20Configlets&group_desc=Updated%20description%20for%20SNMP%20configlet%20group&group_type=staticgroup&selected_entity=[101,102]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| group_id | long | yes | IDs of the configlet group that needs to be updated |
| group_name | - | No | Updated name of the configlet group. |
| group_desc | - | No | Updated comment on purpose or characteristics of the configlet group |
| group_type | - | yes | Specify the type of configlet group need to be created 1. staticgroup - If group is created of configlets 2. subgroup - if the newly created configlet group is the group of existing configlet group |
| selected_entity | JSONArray | yes | Params values can either be list of configlet Ids or list of configlet group Ids based on the group type. If group_type is "staticgroup" then "selected_entity" is list of configlets If group_type is "subgroup" then "selected_entity" is list of configlet group |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Configlet group is updated successfully.",
  "isSuccess": true
}
```
