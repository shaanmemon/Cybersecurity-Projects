from report import generate_report
from scanner import check_connectivity
import analyzer
url = input("Enter API URL: ")
print("\nConnecting...")

result = check_connectivity(url)

if result["success"]:

    print("✔ Connected")
    print(f"Status Code   : {result['status_code']}")
    print(f"Response Time : {result['response_time']} ms")

    # ===========================
    # Security Headers Analysis
    # ===========================

    print("\nChecking Security Headers...")

    headers = analyzer.check_security_headers(result["response"])

    print("✔ Done")

    print("\n========== Security Header Analysis ==========\n")

    if headers["findings"]:

        print("Missing Security Headers:\n")

    for i, finding in enumerate(headers["findings"], start=1):
            print(f"{i}. {finding['header']}")
            print(f"   Severity      : {finding['severity']}")
            print(f"   Description   : {finding['description']}")
            print(f"   Recommendation: {finding['recommendation']}\n")

    else:

        print("✔ All recommended security headers are present.")

    # ===========================
    # Authentication Analysis
    # ===========================

    print("\nChecking Authentication...")

    token = None

    auth = analyzer.check_authentication(result["response"], token)

    print("✔ Done")

    print("\n========== Authentication Analysis ==========\n")

    print(f"Authentication Required : {'Yes' if auth['required'] else 'No'}")
    print(f"Authentication Method   : {auth['method']}")
    print(f"Token Provided          : {auth['token']}")
    print(f"Authentication Status   : {auth['status']}")
    print(f"Response Code           : {auth['response_code']}")

    # ===========================
    # HTTP Methods Analysis
    # ===========================

    print("\nChecking HTTP Methods...")

    methods = analyzer.check_http_methods(url)

    print("✔ Done")

    print("\n========== HTTP Methods Analysis ==========\n")

    for method, method_result in methods.items():

        print(f"{method:<8} : {method_result['supported']} ({method_result['status_code']})")

    # ===========================
    # CORS Analysis
    # ===========================

print("\nChecking CORS Configuration...")

cors = analyzer.check_cors(result["response"])

print("✔ Done")

print("\n========== CORS Analysis ==========\n")

print(f"Access-Control-Allow-Origin      : {cors['origin']}")
print(f"Access-Control-Allow-Methods     : {cors['methods']}")
print(f"Access-Control-Allow-Headers     : {cors['headers']}")
print(f"Access-Control-Allow-Credentials : {cors['credentials']}")
print(f"Configuration                    : {cors['configuration']}")
print(f"Risk Level                       : {cors['risk']}")
print(f"Finding                          : {cors['finding']}")

print("\nChecking Rate Limiting...")

rate = analyzer.check_rate_limiting(url)

print("✔ Done")

print("\n========== Rate Limiting Analysis ==========\n")

print(f"Requests Sent          : {rate['requests_sent']}")
print(f"Rate Limiting Detected : {rate['protection']}")
print(f"Limit Reached          : {rate['limit_reached']}")
print(f"Triggered On Request   : {rate['triggered_request']}")
print(f"Final Status Code      : {rate['status_code']}")

print("\nRate Limit Headers\n")

print(f"Limit                  : {rate['headers'].get('X-RateLimit-Limit', 'Not Advertised')}")
print(f"Remaining              : {rate['headers'].get('X-RateLimit-Remaining', 'Not Advertised')}")
print(f"Reset Timestamp        : {rate['reset_timestamp']}")
print(f"Reset Time             : {rate['reset_time']}")
print(f"Retry After            : {rate['headers'].get('Retry-After', 'Not Advertised')}")

print("\nObservation")
print(f"{rate['observation']}")

print("\nRecommendation")
print(f"{rate['recommendation']}")    

print("\n========== Information Disclosure Analysis ==========")

info = analyzer.check_information_disclosure(url)

print(f"Server Information      : {info['server']}")
print(f"Technology Disclosure   : {info['technology']}")
print(f"Debug Messages          : {info['debug']}")
print(f"Internal Information    : {info['internal']}")
print(f"API Key Exposure        : {info['api_key']}")
print(f"Version Disclosure      : {info['version']}")
print(f"Sensitive Data Exposure : {info['sensitive']}")

print("\nObservation")
print(info["observation"])

print("\nRecommendation")
print(info["recommendation"])

print("\n========== BOLA Analysis ==========")

bola = analyzer.check_bola(url)

print(f"Test Performed     : {bola['tested']}")
print(f"Original URL       : {bola['original_url']}")
print(f"Modified URL       : {bola['modified_url']}")
print(f"Result             : {bola['status']}")

print("\nObservation")
print(bola["observation"])

print("\nRecommendation")
print(bola["recommendation"])

print("\n========== Mass Assignment Analysis ==========")

mass = analyzer.check_mass_assignment(url)

print(f"Test Performed      : {mass['tested']}")
print(f"HTTP Method         : {mass['method']}")
print(f"Payload Tested      : {mass['payload']}")
print(f"Response Code       : {mass['status_code']}")
print(f"Result              : {mass['status']}")

print("\nObservation")
print(mass["observation"])

print("\nRecommendation")
print(mass["recommendation"])

# ================= Overall Security Assessment =================

results = {
    "authentication": auth,
    "security_headers": headers,
    "http_methods": methods,
    "cors": cors,
    "rate_limiting": rate,
    "information_disclosure": info,
    "bola": bola,
    "mass_assignment": mass
}

risk = analyzer.calculate_risk_score(results)

print("\n========== Overall Security Assessment ==========\n")

print(f"Overall Risk Level : {risk['risk']}")
print(f"Estimated CVSS     : {risk['cvss']} / 10")
print(f"Risk Score         : {risk['score']}")

print("\nRisk Distribution")
print(f"Critical       : {risk['severity']['Critical']}")
print(f"High           : {risk['severity']['High']}")
print(f"Medium         : {risk['severity']['Medium']}")
print(f"Low            : {risk['severity']['Low']}")
print(f"Informational  : {risk['severity']['Informational']}")

print("\nNote")
print("The Estimated CVSS-Based Risk Score is calculated from")
print("automated security findings and should be used as an")
print("overall security indicator. Manual verification is")
print("recommended using Burp Suite and Postman.")
print("\nGenerating PDF Report...")

filename = generate_report(
    url,
    result,
    headers,
    auth,
    methods,
    cors,
    rate,
    info,
    bola,
    mass,
    risk
)

print(f"\n✔ Report Generated Successfully!")
print(f"Saved As: {filename}")
