import analyzer
from scanner import check_connectivity


def run_scan(url):

    # Connectivity

    result = check_connectivity(url)

    if not result["success"]:
        return None

    # Security Headers

    headers = analyzer.check_security_headers(result["response"])

    # Authentication

    auth = analyzer.check_authentication(result["response"], None)

    # HTTP Methods

    methods = analyzer.check_http_methods(url)

    # CORS

    cors = analyzer.check_cors(result["response"])

    # Rate Limiting

    rate = analyzer.check_rate_limiting(url)

    # Information Disclosure

    info = analyzer.check_information_disclosure(url)

    # BOLA

    bola = analyzer.check_bola(url)

    # Mass Assignment

    mass = analyzer.check_mass_assignment(url)

    # Overall Risk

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

    return {

        "connectivity": result,
        "headers": headers,
        "authentication": auth,
        "methods": methods,
        "cors": cors,
        "rate": rate,
        "information": info,
        "bola": bola,
        "mass": mass,
        "risk": risk

    }
