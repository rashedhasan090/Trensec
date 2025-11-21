class CVEDatabase:
    def __init__(self):
        # Mock database of "recent" vulnerabilities
        self.signatures = [
            {
                'cve_id': 'CVE-2024-1337',
                'name': 'Hypothetical Header RCE',
                'description': 'Remote Code Execution via malicious X-Debug-Mode header.',
                'type': 'header',
                'key': 'X-Debug-Mode',
                'payload': 'system("id")',
                'indicators': ['uid=', 'gid=', 'root']
            },
            {
                'cve_id': 'CVE-2024-9999',
                'name': 'Hypothetical Admin Bypass',
                'description': 'Authentication bypass via specific cookie manipulation.',
                'type': 'cookie',
                'key': 'auth_token',
                'payload': 'admin=true; debug=1',
                'indicators': ['Welcome Admin', 'Dashboard']
            },
             {
                'cve_id': 'CVE-2025-0001',
                'name': 'Future SQL Injection',
                'description': 'SQL Injection in search parameter.',
                'type': 'param',
                'key': 'q',
                'payload': "' OR 1=1 --",
                'indicators': ['SQL syntax', 'mysql_fetch']
            }
        ]

    def get_signatures(self):
        return self.signatures
