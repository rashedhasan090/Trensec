import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class AIEngine:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def analyze(self, cve_id, request_data, response_data):
        """
        Analyzes the request/response pair to verify if the CVE exploit was successful.
        """
        if not self.client:
            return self._mock_analysis(cve_id, response_data)

        prompt = f"""
        You are a security analyst. Analyze the following HTTP response to determine if the exploit for {cve_id} was successful.
        
        CVE ID: {cve_id}
        Request Payload: {request_data}
        Response Body Snippet:
        {response_data[:1000]}
        
        Reply with JSON only: {{"vulnerable": boolean, "confidence": float, "reason": "string"}}
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content
        except Exception as e:
            return {"vulnerable": False, "confidence": 0.0, "reason": f"AI Error: {e}"}

    def _mock_analysis(self, cve_id, response_data):
        """
        Mock analysis for demonstration purposes when no API key is present.
        """
        # Simple heuristic simulation of "AI" reasoning
        if "uid=" in response_data or "root" in response_data:
             return {
                 "vulnerable": True, 
                 "confidence": 0.95, 
                 "reason": "Detected standard RCE output (uid/gid) in response."
             }
        elif "Welcome Admin" in response_data:
            return {
                "vulnerable": True,
                "confidence": 0.90,
                "reason": "Detected administrative access indicators."
            }
        elif "SQL syntax" in response_data:
             return {
                "vulnerable": True,
                "confidence": 0.85,
                "reason": "Detected database error messages indicating SQL injection."
            }
            
        return {
            "vulnerable": False, 
            "confidence": 0.1, 
            "reason": "No clear indicators of exploitation found in the response."
        }
