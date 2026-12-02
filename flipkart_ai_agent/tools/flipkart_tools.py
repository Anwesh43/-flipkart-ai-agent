from services.serp_service import SerpService

serpService = SerpService()

def searchProductsInFlipkart(query : str):
    print(f"Calling searchProductsInFlipkart tool for {query}")
    return serpService.searchFlipkartProducts(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool for {productId}")
    return serpService.getProductDetails(productId=productId)

def getTools():
    tools = []
    tools.append(searchProductsInFlipkart)
    tools.append(getProductDetails)
    return tools 
