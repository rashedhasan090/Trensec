from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/')
def index():
    # Simulate CVE-2024-1337 (Header RCE)
    debug_mode = request.headers.get('X-Debug-Mode')
    if debug_mode and 'system("id")' in debug_mode:
        return "uid=0(root) gid=0(root) groups=0(root)"
    
    # Simulate CVE-2024-9999 (Cookie Admin Bypass)
    auth_cookie = request.cookies.get('auth_token')
    if auth_cookie and 'admin=true' in auth_cookie and 'debug=1' in auth_cookie:
        return "<h1>Welcome Admin</h1><p>Dashboard Access Granted</p>"

    # Simulate CVE-2025-0001 (SQLi)
    q = request.args.get('q')
    if q and "' OR 1=1" in q:
        return "Error: You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version"

    return "Welcome to the test server. No vulnerabilities triggered."

if __name__ == '__main__':
    app.run(port=5000)
