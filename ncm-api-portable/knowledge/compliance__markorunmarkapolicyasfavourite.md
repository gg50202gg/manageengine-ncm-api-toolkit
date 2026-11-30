# Mark or Unmark a Policy as Favourite — NCM REST API

- Category: Compliance
- Endpoint: addRemovePolicyAsFavourite
- Method: POST
- Path: /api/json/ncmcompliance/addRemovePolicyAsFavourite
- Anchor: markorunmarkapolicyasfavourite
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#markorunmarkapolicyasfavourite

## Description

Allows to add or remove a policy as favourite

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/addRemovePolicyAsFavourite?apiKey=********&POLICY_ID=301&ADD_AS_FAV=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| ADD_AS_FAV | boolean | yes | Boolean value indicating if the policy is to be added as favourite or not |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Policy successfully marked as favourite.","isSuccess":true}
```
