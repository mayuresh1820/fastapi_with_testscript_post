import requests
import json

API_URL = "http://127.0.0.1:8000/search"

def test_api(query: str):

    
    print("STARTING API TEST")
    

    #normalization
    print("\nSTEP 0: Normalizing Query")

    original_query = query
    normalized_query = query.strip().lower()

    print("Original Query   :", repr(original_query))
    print("Normalized Query :", repr(normalized_query))

    #request payload
    payload = {
        "query": normalized_query
    }

    print("\nSTEP 1: Preparing Request")
    print("API URL       :", API_URL)
    print("HTTP Method   : POST")
    print("Request Body  :")
    print(json.dumps(payload))

    try:
        #api call
        print("\nSTEP 2: Sending API Request")
        response = requests.post(API_URL, json=payload)

        #response's metadata
        print("\nSTEP 3: Response Received")
        print("Status Code   :", response.status_code)
        print("Response Headers:")
        print(response.headers)

        #error handling
        if response.status_code != 200:
            print("\nSTEP 4: API Returned Error")
            print("Raw Response Text:")
            print(response.text)

            return {
                "status_code": response.status_code,
                "error": response.text
            }

        #parse response
        result = response.json()

        print("\nSTEP 5: Parsed JSON Response")
        print(json.dumps(result, indent=4))

        return result

    except Exception as e:
        print("\nEXCEPTION OCCURRED")
        print("Exception Type :", type(e).__name__)
        print("Exception Msg  :", str(e))

        return {
            "error": str(e)
        }


#runtest 
if __name__ == "__main__":
    response = test_api("  Polycab 4 SQMM 4 Core   ")
    print("\nFINAL RESPONSE RECEIVED BY TEST SCRIPT")
    print(response)