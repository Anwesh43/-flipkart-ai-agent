from services.serp_service import SerpService

serpService = SerpService()

def searchProductsInFlipkart(query : str):
    print(f"Calling searchProductsInFlipkart tool for {query}")
    return serpService.searchFlipkartProducts(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool for {productId}")
    return serpService.getProductDetails(productId=productId)

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Written html to {fileName}, please don't display html to user"
    }

def getTools():
    tools = []
    tools.append(searchProductsInFlipkart)
    tools.append(getProductDetails)
    tools.append(writeHTML)
    return tools 
