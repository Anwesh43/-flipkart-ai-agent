from tools.flipkart_tools import searchProductsInFlipkart, getProductDetails 
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"writing details with file {fileName}")

if __name__ == "__main__":
    products = searchProductsInFlipkart(query="iphone")
    writeFile("test_iphone_search.json", products)
    if len(products) > 0:
        productId = products[0]["product_id"]
        writeFile(f"test_prod_{productId}.json", getProductDetails(productId=productId))
    