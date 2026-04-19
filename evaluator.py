from datetime import datetime

def evaluate_response(url, status_code, latency, error):
    """
    Evaluates the HTTP response, checks for slow latency, 
    and returns a dictionary for the Data Store.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    latency_threshold = 2.0  # Flag anything taking longer than 2 seconds
    
    # Package the data for JSON storage
    log_entry = {
        "timestamp": timestamp,
        "url": url,
        "status_code": status_code,
        "latency": latency,
        "error": error,
        "status": "FAILURE"
    }

    if status_code == 200:
        if latency > latency_threshold:
            print(f"[{timestamp}] WARNING: {url:<30} - SLOW RESPONSE (Latency: {latency}s)")
            log_entry["status"] = "SLOW"
        else:
            print(f"[{timestamp}] SUCCESS: {url:<30} - Status: {status_code}, Latency: {latency}s")
            log_entry["status"] = "SUCCESS"
    else:
        if error:
            print(f"[{timestamp}] FAILURE: {url:<30} - Service Unreachable")
        else:
            print(f"[{timestamp}] FAILURE: {url:<30} - Status: {status_code}, Latency: {latency}s")
            
    return log_entry