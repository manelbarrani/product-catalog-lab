# mcp_server.py
import sys
from pathlib import Path
from typing import List
from fastmcp import FastMCP

# Assure que le chemin du projet est trouvable
sys.path.append(str(Path(__file__).parent))

# Importer la "DB" et le modèle depuis main.py
from main import products_db, Product

mcp = FastMCP(
    name="Product Catalog MCP Server",
    # tu peux configurer d'autres paramètres ici
)

@mcp.tool()
def list_products() -> List[dict]:
    """List all available products with their ID, name, price, and description."""
    # product.model_dump() fournit un dict Pydantic v2
    return [product.model_dump() for product in products_db]

@mcp.tool()
def get_product(product_id: int) -> dict:
    """Retrieve details of a specific product by its ID.
    Args:
        product_id: The unique identifier of the product
    """
    for product in products_db:
        if product.id == product_id:
            return product.model_dump()
    return {"error": "Product not found"}

if __name__ == "__main__":
    # Lancement du serveur MCP (par défaut port 8001)

    mcp.run(host="127.0.0.1", port=8001)