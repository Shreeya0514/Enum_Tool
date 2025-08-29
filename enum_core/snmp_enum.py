# enum_core/snmp_enum.py
from pysnmp.hlapi import *
import json

def snmp_walk(target, community='public', port=161, timeout=2):
    result = {}
    try:
        for (errorIndication,
             errorStatus,
             errorIndex,
             varBinds) in bulkCmd(
                SnmpEngine(),
                CommunityData(community, mpModel=0),
                UdpTransportTarget((target, port), timeout=timeout),
                ContextData(),
                0, 25,  # non-repeaters, max-repetitions
                ObjectType(ObjectIdentity('1.3.6.1.2.1')),  # system subtree
                lookupMib=False
                ):
            if errorIndication:
                return {'error': str(errorIndication)}
            elif errorStatus:
                return {'error': f'{errorStatus.prettyPrint()}'}
            else:
                for varBind in varBinds:
                    oid, val = varBind
                    result[str(oid)] = str(val)
        return result
    except Exception as e:
        return {'error': str(e)}
