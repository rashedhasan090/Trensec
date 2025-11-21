import requests
from rich.console import Console
from .cve_db import CVEDatabase
from .ai_engine import AIEngine

console = Console()

class Scanner:
    def __init__(self, target):
        self.target = target
        self.cve_db = CVEDatabase()
        self.ai_engine = AIEngine()
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'Trensec-Scanner/1.0'})

    def run(self):
        signatures = self.cve_db.get_signatures()
        console.print(f"[bold blue][*] Starting scan on {self.target} with {len(signatures)} signatures...[/bold blue]")
        
        for sig in signatures:
            self._test_signature(sig)

    def _test_signature(self, sig):
        console.print(f"[grey50][*] Testing {sig['cve_id']}: {sig['name']}...[/grey50]")
        
        try:
            response = None
            if sig['type'] == 'header':
                headers = {sig['key']: sig['payload']}
                response = self.session.get(self.target, headers=headers, timeout=5)
            elif sig['type'] == 'cookie':
                cookies = {sig['key']: sig['payload']}
                response = self.session.get(self.target, cookies=cookies, timeout=5)
            elif sig['type'] == 'param':
                params = {sig['key']: sig['payload']}
                response = self.session.get(self.target, params=params, timeout=5)

            if response:
                # First pass: Signature match
                potential_match = any(ind in response.text for ind in sig['indicators'])
                
                if potential_match:
                    console.print(f"[yellow][!] Potential match for {sig['cve_id']}! Engaging AI verification...[/yellow]")
                    
                    # Second pass: AI Verification
                    analysis = self.ai_engine.analyze(sig['cve_id'], sig['payload'], response.text)
                    
                    if isinstance(analysis, dict) and analysis.get('vulnerable'):
                        console.print(f"[bold green][+] CONFIRMED {sig['cve_id']}![/bold green]")
                        console.print(f"    Confidence: {analysis['confidence']}")
                        console.print(f"    AI Reason: {analysis['reason']}")
                    else:
                        console.print(f"[red][-] AI dismissed {sig['cve_id']} (False Positive).[/red]")
                        if isinstance(analysis, dict):
                            console.print(f"    Reason: {analysis.get('reason')}")

        except requests.RequestException as e:
            console.print(f"[red][!] Connection error: {e}[/red]")
