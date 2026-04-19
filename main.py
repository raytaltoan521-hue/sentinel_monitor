import time
from poller import ping_service
from evaluator import evaluate_response
from storage import log_to_json

def load_urls(file_path="urls.txt"):
    """Reads URLs from the text file."""
    with open(file_path, 'r') as file:
        return [line.strip() for line in file if line.strip()]

if __name__ == "__main__":
    print("--- SENTINEL MONITOR INITIALIZING ---\n")
    urls = load_urls()
    
    try:
        # The Scheduler: An infinite loop that runs every 60 seconds
        while True:
            print(f"\n--- Starting Polling Cycle ---")
            for target in urls:
                # 1. The Poller: Send the request
                status, latency, err = ping_service(target)
                
                # 2. The Evaluator: Check the status and print to CLI
                log_data = evaluate_response(target, status, latency, err)
                
                # 3. The Data Store: Save the historical data
                log_to_json(log_data)
                
            print("--- Cycle Complete. Sleeping for 60 seconds... (Press Ctrl+C to stop) ---")
            
            # Pause the script for 60 seconds before looping again
            time.sleep(60)
            
    except KeyboardInterrupt:
        # Allows you to cleanly stop the program by pressing Ctrl+C in the terminal
        print("\n--- SENTINEL SHUTTING DOWN ---")