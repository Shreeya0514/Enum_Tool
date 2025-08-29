# enum_core/smb_enum.py
from smb.SMBConnection import SMBConnection

def smb_list_shares(ip, username='', password='', domain='', port=445):
    """
    Attempts to connect to SMB and list available shares.
    Returns a dictionary of results or error message.
    """
    result = {'status': 'failed', 'shares': []}
    try:
        conn = SMBConnection(username, password, 'enum_tool', 'target', domain=domain, use_ntlm_v2=True)
        connected = conn.connect(ip, port, timeout=5)
        if connected:
            shares = conn.listShares()
            result['status'] = 'success'
            result['shares'] = [share.name for share in shares if not share.isSpecial]
        else:
            result['error'] = 'Connection failed'
    except Exception as e:
        result['error'] = str(e)
    return result
