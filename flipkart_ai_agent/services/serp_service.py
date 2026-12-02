from services.base_http_client import BaseHTTPClient
from dotenv import load_dotenv 
import os 

load_dotenv()

class SerpService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]
        self.productResults = {}

    def _handleError(self, e):
        print("Error", str(e))
        return {
            "status": "error",
            "message": str(e)
        }

    def searchFlipkartProducts(self, query : str):
        try:
            qpParams = {
                "engine": "flipkart",
                "api_key": self.apiKey,
                "q": query 
            }
            response = self.client.getCall("search", qpParams=qpParams)
            results = []
            keys = ["rating", "title", "price", "product_id"]
            mapKey = "product_id"
            if "organic_results" in response:
                organicResults = response["organic_results"]
                for result in organicResults:
                    obj = {}
                    for key in keys:
                        if key in result:
                             obj[key] = result[key]
                    if mapKey in result:
                        self.productResults[mapKey] = result 
                    self.productResults[obj["product_id"]] = obj 
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(e)


    def getProductDetails(self, productId : str):
        if productId in self.productResults:
            return self.productResults[productId]
        return {}
    