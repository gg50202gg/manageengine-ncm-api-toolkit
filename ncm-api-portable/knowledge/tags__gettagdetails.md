# Get Tag Details — NCM REST API

- Category: Tags
- Endpoint: tagPreRenders
- Method: GET
- Path: /api/json/ncmtags/tagPreRenders
- Anchor: gettagdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#gettagdetails

## Description

Retrieves detailed information of a tag, including their names, display names, tagID, descriptions, and associated custom column values.

## Example URL

```
http://localhost:8060/api/json/ncmtags/tagPreRenders?apiKey=********&TAG_ID=501
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TAG_ID | long | No | Unique identifier for the tag for which details need to be fetched |

## Sample response (HTTP 200)

```json
{"tagDisplayName":"Chennai","customColName1":"Custom Column 1","TAG_NAMES":["Chennai"],"Description":"Chennai specific objects","tagId":"1","availableProbeList":[],"tagName":"TestTag","TAG_DISPLAYNAMES":["Chennai"],"customColVal1":"","customColName3":"Custom Column 3","customColName2":"Custom Column 2","customColVal3":"","customColVal2":""}
```
