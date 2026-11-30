# Programmable Configlet Execution Details — NCM REST API

- Category: Configlets
- Endpoint: proConfigletsExecutionPrerender
- Method: GET
- Path: /api/json/ncmconfiglets/proConfigletsExecutionPrerender
- Anchor: programmableconfigletexecutiondetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#programmableconfigletexecutiondetails

## Description

Fetches pre-execution details for a configlet before deployment(i.e before applying them on the device)

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/proConfigletsExecutionPrerender?apiKey=********&configlet_id=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| configlet_id | long | yes | Id of the programmable configlet. Mandatory while updating the configlet |

## Sample response (HTTP 200)

```json
{
  "TEMPLATE_NAMES": [
    "Cisco_Syslog_Configurations",
    "SNMP_Disable",
    "Cisco_Change_Password_Script",
    "Cisco_PIX_ASA_7_x_Forward_Syslog_Script",
    "AlliedTelesis_87XX_Disable_Change_detection",
    "Fortigate_Firewall_V4_Enable_Change_detection",
    "DHCP Snooping Vlan",
    "Cisco_Show_Version_Script",
    "Show Version Script"
  ],
  "VendorName": "Cisco",
  "Description": "Changes the description of the interfaces with the matching string",
  "TemplateType": "PROG_CONFIGLET_MODE",
  "templateId": 19,
  "TemplateContents": "#foreach( $interface in $device.interfaces() )n#set( $desc = $device.execute(""show interfaces $interface description"") )n#if( $desc.toString().contains($match_string) )n$device.execute(""config t"")n$device.execute(""interface $interface"")n$device.execute(""description $new_description"")n$device.execute(""end"")n#endn#end",
  "VENDOR_NAMES": [
    {
      "DisplayName": "All",
      "Name": "All"
    },
    {
      "DisplayName": "HPE (3Com)",
      "Name": "3Com"
    },
    {
      "DisplayName": "Acme Packet",
      "Name": "AcmePacket"
    },
    {
      "DisplayName": "ZTE",
      "Name": "ZTE"
    },
    {
      "DisplayName": "ZyXEL",
      "Name": "ZyXEL"
    }
  ],
  "BACKUP_BEFORE_TEMPLATE": true,
  "ConfigletTypes": {
    "ADVANCED_COMMAND_LINE_MODE": "Advanced Script Execution Mode",
    "COMMAND_LINE_MODE": "Script Execution Mode",
    "TFTP_FILE_TRANSFER_MODE": "File Transfer Mode",
    "PROG_CONFIGLET_MODE": "Programmable Configlets Mode"
  },
  "executionContext": "Multiple_Device",
  "BACKUP_AFTER_TEMPLATE": true,
  "TemplateName": "Cisco - Change Interface Description",
  "LOGIN_NAME": "system"
}
```
