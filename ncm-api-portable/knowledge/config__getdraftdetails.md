# Get Draft Details — NCM REST API

- Category: Config
- Endpoint: getDraftDetails
- Method: GET
- Path: /api/json/ncmconfig/getDraftDetails
- Anchor: getdraftdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getdraftdetails

## Description

Fetches detailed information about a specific draft configuration, including its differences from the base version, associated device, file contents, and snapshot metadata. Useful for reviewing, validating, or comparing draft changes before applying them.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getDraftDetails?apiKey=********&DRAFT_ID=2&snapType=ConfigDraft
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DRAFT_ID | long | yes | Unique ID of the draft whose details are to be fetched. |
| snapType | - | No | Provide the snapshot as "ConfigDraft" to get snapshot metadata |

## Sample response (HTTP 200)

```json
{
  "draftId": 2,
  "baseVersionDiff": {
    "modifiedCount": "0",
    "RIGHT_RESOURCE_NAME": "10.5.X.X",
    "RIGHT_VERSION_NO": "Draft002",
    "LEFT_FILE_TYPE": "Running",
    "addedCount": "0",
    "LEFT_RESOURCE_NAME": "10.5.X.X",
    "LEFT_CONFIG_ID": "305",
    "RIGHT_CONFIG_ID": "2",
    "deltedCount": "0",
    "LEFT_VERSION_NO": "Version 3",
    "LEFT_CONFIG_TYPE": "VERSION",
    "RIGHT_CONFIG_TYPE": "DRAFT",
    "RIGHT_FILE_TYPE": "Draft"
  },
  "isDwdAllowed": false,
  "FILETYPE": "Running",
  "Annotation": "Running Version 3",
  "modifiedOn": "Oct 31, 2025 04:24 PM",
  "versionId": 305,
  "ownerName": "admin",
  "snapDetails": {
    "snapList": [
      {
        "indexCount": 0,
        "ondemandWidget": false,
        "refresh": false,
        "type": "DraftSummary",
        "sizex": 10,
        "expand": false,
        "apiurl": "/client/api/json/ncmconfig/getDraftDetails",
        "rowNum": 1,
        "parameter": "DRAFT_ID",
        "isEnabled": true,
        "colNum": 1,
        "name": "ncm.configdraft.summary",
        "header": false,
        "id": 401,
        "snapid": 401,
        "expandtime": false,
        "parameters": [],
        "sizey": 12,
        "timeSelection": false,
        "desc": "webclient.snapshot.name.Draft.Summary"
      }
    ],
    "snapshotID": "31",
    "snapshotDesc": "snapshot.desc.configdraft",
    "snapshotName": "ConfigDraft",
    "tabs": {
      "tabs": [],
      "tabWidgets": {}
    },
    "timeSelectionNeeded": false,
    "yScale": 25,
    "maxColumns": 10
  },
  "RESOURCENAME": "10.5.X.X",
... (66 lines total)
```
