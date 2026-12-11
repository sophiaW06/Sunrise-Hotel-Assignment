"""
# currency conversion API will be here 
# installing requests module to communicate with API 

"""

import requests #libary to communicate and send API requests 
def convert_currency(amount, to_currency):
    #base currency is GBP for this API endpoint
    url = "https://open.er-api.com/v6/latest/GBP"
    try:
        response = requests.get(url, timeout=10) #sending request to er api
        response.raise_for_status() #making sure this is successful 
        data = response.json() #converting to json formatted data because that's what er api responds in...
        if data["result"] == "success": 
            rates = data["rates"] #extracting rates from data
            exchange_rate = rates[to_currency.upper()]
            converted_amount = amount * exchange_rate
            print("Successfully converted currency!")
            return round(converted_amount, 2) #rounded to 2 d.p
        else:
            print("Error: Failure to retrieve exchange rates.")
            return None
    except requests.exceptions.RequestException:
        print("Error: Unable to connect to ER API. Please try again later.")
        return None

    except KeyError:
        print("Error: Invalid currency.")
        return None


#testing the currency converter
if __name__ == "__main__":

    test_amount = 260.00

    print("SUNRISE HOTEL CURRENCY TEST")
    print("---------------------------")

    euros = convert_currency(test_amount, "EUR")
    if euros is not None:
        print(f"£{test_amount:.2f} = €{euros:.2f}")

    dollars = convert_currency(test_amount, "USD")
    if dollars is not None:
        print(f"£{test_amount:.2f} = ${dollars:.2f}")

