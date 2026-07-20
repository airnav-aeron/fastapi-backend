from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Website Backend")

@app.get("/", response_class=HTMLResponse)
def home():
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Lumière Botanicals</title>
        <style>
            body {
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                background-color: #fdfdfd;
                color: #222;
                margin: 0;
                padding: 0;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                height: 100vh;
                text-align: center;
            }
            .hero {
                max-width: 600px;
                padding: 50px;
                background: #ffffff;
                box-shadow: 0 10px 30px rgba(0,0,0,0.03);
            }
            h1 {
                font-weight: 300;
                letter-spacing: 4px;
                margin-bottom: 15px;
                text-transform: uppercase;
            }
            p {
                font-weight: 300;
                color: #666;
                line-height: 1.8;
                margin-bottom: 30px;
            }
            .button {
                display: inline-block;
                padding: 12px 24px;
                border: 1px solid #222;
                color: #222;
                text-decoration: none;
                text-transform: uppercase;
                font-size: 11px;
                letter-spacing: 2px;
                transition: all 0.3s ease;
            }
            .button:hover {
                background-color: #222;
                color: #fff;
            }
        </style>
    </head>
    <body>
        <div class="hero">
            <h1>Lumière</h1>
            <p>Experience our latest botanical serum. Crafted for calm, clarity, and a flawless routine.</p>
            <a href="/docs" class="button">View API Documentation</a>
        </div>
    </body>
    </html>
    """
    return html_content

# We will keep your old endpoint here so the API still functions!
@app.get("/products/featured")
def get_featured_product():
    return {
        "id": 1,
        "name": "Lumière Botanical Serum",
        "aesthetic": "Minimalist",
        "status": "In Stock"
    }