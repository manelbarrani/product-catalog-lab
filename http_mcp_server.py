# http_mcp_server.py
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from main import products_db

app = FastAPI(title="HTTP MCP Server for Product Catalog")

@app.get("/tools/list_products")
def list_products_tool():
    """List all available products"""
    return [p.model_dump() for p in products_db]

@app.get("/tools/get_product/{product_id}")
def get_product_tool(product_id: int):
    """Get product by ID"""
    for p in products_db:
        if p.id == product_id:
            return p.model_dump()
    return JSONResponse({"error": "Product not found"}, status_code=404)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
