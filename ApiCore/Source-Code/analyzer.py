# analyzer.py

def check_security_headers(response):

    findings = []

    headers = response.headers

    security_headers = [
        {
            "header": "Content-Security-Policy",
            "severity": "High",
            "description": "Helps prevent Cross-Site Scripting (XSS) and content injection attacks.",
            "recommendation": "Implement a Content-Security-Policy header."
        },
        {
            "header": "Strict-Transport-Security",
            "severity": "High",
            "description": "Forces browsers to communicate over HTTPS only.",
            "recommendation": "Enable the Strict-Transport-Security (HSTS) header."
        },
        {
            "header": "X-Frame-Options",
            "severity": "Medium",
            "description": "Protects the application from clickjacking attacks.",
            "recommendation": "Set X-Frame-Options to DENY or SAMEORIGIN."
        },
        {
            "header": "X-Content-Type-Options",
            "severity": "Medium",
            "description": "Prevents browsers from MIME-type sniffing.",
            "recommendation": "Set X-Content-Type-Options to nosniff."
        },
        {
            "header": "Referrer-Policy",
            "severity": "Low",
            "description": "Controls how much referrer information is shared.",
            "recommendation": "Configure an appropriate Referrer-Policy."
        },
        {
            "header": "Permissions-Policy",
            "severity": "Low",
            "description": "Restricts access to browser features and APIs.",
            "recommendation": "Configure a suitable Permissions-Policy."
        }
    ]

    for rule in security_headers:
        if rule["header"] not in headers:
            findings.append(rule)

    return {
        "missing_headers": len(findings),
        "findings": findings
    }

def check_authentication(response, token=None):

    auth_required = False
    auth_method = "None"
    auth_status = "Not Required"

    # Check if authentication is required
    if response.status_code in [401, 403]:
        auth_required = True
        auth_method = "Not Advertised"

    # Check WWW-Authenticate header
    if "WWW-Authenticate" in response.headers:

        auth_required = True

        www_auth = response.headers["WWW-Authenticate"].lower()

        if "bearer" in www_auth:
            auth_method = "Bearer Token"

        elif "basic" in www_auth:
            auth_method = "Basic Authentication"

        else:
            auth_method = "Not Advertised"

    # If user provides a token
    if token:

        if token.count(".") == 2:
            auth_method = "JWT"

        else:
            auth_method = "Bearer Token"

    # Authentication Status
    if auth_required:

        if response.status_code == 200:
            auth_status = "Successful"

        else:
            auth_status = "Access Denied"

    return {
        "required": auth_required,
        "method": auth_method,
        "token": "Yes" if token else "No",
        "status": auth_status,
        "response_code": response.status_code
    }

from unittest import result

import requests

def check_http_methods(url):

    methods = ["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"]

    results = {}

    for method in methods:

        try:
            response = requests.request(method, url, timeout=5)

            status = response.status_code

            # Determine support status
            if status in [200, 201, 202, 204, 401, 403]:

                support = "Supported"

            elif status in [405, 501]:

                support = "Not Supported"

            elif status == 404:

                support = "Undetermined"

            else:

                support = "Unknown"

            results[method] = {
                "supported": support,
                "status_code": status
            }

        except requests.exceptions.RequestException:

            results[method] = {
                "supported": "Error",
                "status_code": "N/A"
            }

    return results

def check_cors(response):

    headers = response.headers

    origin = headers.get("Access-Control-Allow-Origin", "Not Advertised")
    methods = headers.get("Access-Control-Allow-Methods", "Not Advertised")
    allowed_headers = headers.get("Access-Control-Allow-Headers", "Not Advertised")
    credentials = headers.get("Access-Control-Allow-Credentials", "Not Advertised")

    # Configuration
    if origin == "*":
        configuration = "Public"

    elif origin == "Not Advertised":
        configuration = "Not Configured"

    else:
        configuration = "Restricted"

    # Risk Level
    if origin == "*" and credentials.lower() == "true":
        risk = "High"
        finding = "Wildcard Origin with Credentials"

    else:
        risk = "Informational"
        finding = "No CORS Misconfiguration Detected"

    return {
        "origin": origin,
        "methods": methods,
        "headers": allowed_headers,
        "credentials": credentials,
        "configuration": configuration,
        "risk": risk,
        "finding": finding
    }
import requests
from datetime import datetime, timezone

def check_rate_limiting(url):

    headers_found = {}

    requests_sent = 10
    limit_reached = False
    triggered_request = "Not Reached"
    final_status = None

    rate_headers = [
        "X-RateLimit-Limit",
        "X-RateLimit-Remaining",
        "X-RateLimit-Reset",
        "Retry-After"
    ]

    for i in range(requests_sent):

        response = requests.get(url)

        final_status = response.status_code

        if response.status_code == 429:
            limit_reached = True
            triggered_request = i + 1

        for header in rate_headers:
            if header in response.headers:
                headers_found[header] = response.headers[header]

    if headers_found:
        protection = "Yes"
        observation = "Rate limiting mechanism detected."
        recommendation = "Maintain the current rate limiting configuration."
    else:
        protection = "No"
        observation = "No evidence of rate limiting was observed during testing."
        recommendation = "Implement rate limiting to improve API security."

    reset_timestamp = headers_found.get("X-RateLimit-Reset", "Not Advertised")

    if reset_timestamp != "Not Advertised":
        try:
            reset_time = datetime.fromtimestamp(
                int(reset_timestamp),
                tz=timezone.utc
            ).strftime("%d %b %Y, %I:%M:%S %p UTC")
        except:
            reset_time = "Unable to Convert"
    else:
        reset_time = "Not Advertised"

    return {

        "requests_sent": requests_sent,

        "protection": protection,

        "limit_reached": "Yes" if limit_reached else "No",

        "triggered_request": triggered_request,

        "status_code": final_status,

        "headers": headers_found,

        "reset_timestamp": reset_timestamp,

        "reset_time": reset_time,

        "observation": observation,

        "recommendation": recommendation
    }
import requests
import re 

def check_information_disclosure(url):
    response = requests.get(url)
    headers = response.headers
    body = response.text

    result = {}

    # ----------------------------
    # Server Information
    # ----------------------------
    result["server"] = headers.get("Server", "Not Exposed")

    # ----------------------------
    # Technology Disclosure
    # ----------------------------
    result["technology"] = headers.get("X-Powered-By", "Not Exposed")

    # ----------------------------
    # Debug Messages
    # ----------------------------
    debug_patterns = [
        "traceback",
        "exception",
        "stack trace",
        "sql syntax",
        "fatal error",
        "warning:",
        "notice:",
        "debug"
    ]

    found_debug = "Not Exposed"

    for pattern in debug_patterns:
        if pattern.lower() in body.lower():
            found_debug = pattern
            break

    result["debug"] = found_debug

    # ----------------------------
    # Internal Information
    # ----------------------------
    internal_patterns = [
        r"\b(?:\d{1,3}\.){3}\d{1,3}\b",                 # IP Address
        r"/var/www/.*",
        r"C:\\.*",
        r"/home/.*"
    ]

    found_internal = "Not Exposed"

    for pattern in internal_patterns:
        match = re.search(pattern, body)

        if match:
            found_internal = match.group()
            break

    result["internal"] = found_internal

    # ----------------------------
    # API Key / Token Exposure
    # ----------------------------
    api_patterns = [
        r"AIza[0-9A-Za-z\-_]{35}",          # Google API Key
        r"sk_live_[A-Za-z0-9]+",
        r"sk_test_[A-Za-z0-9]+",
        r"Bearer\s+[A-Za-z0-9\-._~+/]+=*",
        r"eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+"   # JWT
    ]

    found_api = "Not Exposed"

    for pattern in api_patterns:
        match = re.search(pattern, body)

        if match:
            found_api = match.group()
            break

    result["api_key"] = found_api

    # ----------------------------
    # Version Disclosure
    # ----------------------------
    version = headers.get("API-Version")

    if version is None:
        version = headers.get("X-API-Version")

    if version is None:
        version = "Not Exposed"

    result["version"] = version

    # ----------------------------
    # Sensitive Data Exposure
    # ----------------------------
    sensitive_patterns = [
        "password",
        "credit_card",
        "cvv",
        "ssn",
        "aadhaar",
        "secret"
    ]

    found_sensitive = "Not Exposed"

    for pattern in sensitive_patterns:
        if pattern.lower() in body.lower():
            found_sensitive = pattern
            break

    result["sensitive"] = found_sensitive

    # ----------------------------
    # Observation
    # ----------------------------
    # Observation

    if (
        result["debug"] == "Not Exposed"
        and result["internal"] == "Not Exposed"
        and result["api_key"] == "Not Exposed"
        and result["sensitive"] == "Not Exposed"
    ):
        observation = "No sensitive information disclosure detected."
        recommendation = "Continue restricting unnecessary information in API responses."
    else:
        observation = "Sensitive information disclosure detected."
        recommendation = "Remove unnecessary sensitive information from API responses."

    result["observation"] = observation
    result["recommendation"] = recommendation

    return result

import requests
import re

def check_bola(url):

    result = {}

    # Check if URL contains a numeric object ID
    match = re.search(r'/(\d+)(?=/|$)', url)

    if not match:
        result["tested"] = "No"
        result["original_url"] = url
        result["modified_url"] = "Not Applicable"
        result["status"] = "Not Tested"
        result["observation"] = "No numeric object identifier found in the URL."
        result["recommendation"] = "Provide an endpoint containing an object ID to perform BOLA testing."

        return result

    original_id = int(match.group(1))
    modified_id = original_id + 1

    modified_url = url.replace(f"/{original_id}", f"/{modified_id}", 1)

    try:
        original_response = requests.get(url)
        modified_response = requests.get(modified_url)

        result["tested"] = "Yes"
        result["original_url"] = url
        result["modified_url"] = modified_url

        # Basic comparison
        if (
            original_response.status_code == 200
            and modified_response.status_code == 200
            and original_response.text != modified_response.text
        ):
            result["status"] = "Potentially Vulnerable"
            result["observation"] = "The modified object ID returned a different successful response."
            result["recommendation"] = "Verify object-level authorization for each request."

        else:
            result["status"] = "No Evidence Observed"
            result["observation"] = "No unauthorized object access observed during testing."
            result["recommendation"] = "Continue enforcing object-level authorization."

    except Exception as e:
        result["tested"] = "Error"
        result["status"] = "Error"
        result["observation"] = str(e)
        result["recommendation"] = "Verify API availability."

    return result

import requests

def check_mass_assignment(url):

    result = {}

    payload = {
        "isAdmin": True,
        "role": "admin",
        "admin": True,
        "permission": "admin",
        "accessLevel": "superuser",
        "userType": "administrator"
    }

    try:
        response = requests.post(url, json=payload)

        result["tested"] = "Yes"
        result["method"] = "POST"
        result["payload"] = "Common Privileged Parameters"
        result["status_code"] = response.status_code

        if response.status_code in [200, 201]:
            result["status"] = "Authorization Verification Required"
            result["observation"] = (
                "The API accepted a request containing additional privileged properties."
            )
            result["recommendation"] = (
                "Verify that unexpected properties are rejected through server-side validation."
            )

        elif response.status_code in [400, 401, 403, 405]:
            result["status"] = "No Evidence Observed"
            result["observation"] = (
                "No unexpected property acceptance observed during testing."
            )
            result["recommendation"] = (
                "Continue validating request properties on the server."
            )

        else:
            result["status"] = "Manual Verification Required"
            result["observation"] = (
                "The API returned an unexpected response."
            )
            result["recommendation"] = (
                "Review the endpoint manually using Burp Suite or Postman."
            )

    except Exception as e:
        result["tested"] = "Error"
        result["method"] = "POST"
        result["payload"] = "payload"
        result["status_code"] = "N/A"
        result["status"] = "Error"
        result["observation"] = str(e)
        result["recommendation"] = "Verify API availability."

    return result
def calculate_risk_score(results):

    score = 0

    severity = {
        "Critical": 0,
        "High": 0,
        "Medium": 0,
        "Low": 0,
        "Informational": 0
    }

    # Authentication
    if results["authentication"]["status"] != "Protected":
        score += 2
        severity["High"] += 1

    # Security Headers
    missing = results["security_headers"]["missing_headers"]

    if missing >= 5:
        score += 3
        severity["High"] += 1
    elif missing >= 3:
        score += 2
        severity["Medium"] += 1
    elif missing > 0:
        score += 1
        severity["Low"] += 1

    # CORS
    if results["cors"]["risk"] == "High":
        score += 2
        severity["High"] += 1
    elif results["cors"]["risk"] == "Medium":
        score += 1
        severity["Medium"] += 1

    # Rate Limiting
    if results["rate_limiting"]["protection"] == "No":
        score += 2
        severity["Medium"] += 1

    # Information Disclosure
    if results["information_disclosure"]["sensitive"] != "Not Exposed":
        score += 2
        severity["Medium"] += 1

    # BOLA
    if results["bola"]["status"] == "Potentially Vulnerable":
        score += 4
        severity["Critical"] += 1

    # Mass Assignment
    if results["mass_assignment"]["status"] == "Authorization Verification Required":
        score += 3
        severity["High"] += 1

    # Overall Risk
    if score >= 12:
        risk = "Critical"
        cvss = 9.8
    elif score >= 9:
        risk = "High"
        cvss = 8.2
    elif score >= 6:
        risk = "Medium"
        cvss = 6.5
    elif score >= 3:
        risk = "Low"
        cvss = 3.8
    else:
        risk = "Informational"
        cvss = 0.0

    return {
        "score": score,
        "risk": risk,
        "cvss": cvss,
        "severity": severity
    }
