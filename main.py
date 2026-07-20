from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Lumière Serum | V2</title>
        <style>
            body {
                background-color: #ffffff;
                color: #222222;
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                height: 100vh;
                margin: 0;
                text-align: center;
            }
            .product-container {
                max-width: 600px;
                padding: 40px;
            }
            .product-image-placeholder {
                width: 400px;
                height: 400px; /* Perfect 1x1 ratio */
                background-color: #fcfcfc;
                border: 1px solid #e0e0e0;
                margin: 0 auto 40px auto;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #888888;
                font-size: 12px;
                letter-spacing: 3px;
                text-transform: uppercase;
            }
            h1 {
                font-size: 2.2rem;
                font-weight: 300;
                letter-spacing: 6px;
                margin-bottom: 15px;
                text-transform: uppercase;
            }
            p {
                font-size: 1rem;
                line-height: 1.8;
                color: #555555;
                margin-bottom: 35px;
            }
            .badge {
                display: inline-block;
                padding: 10px 20px;
                border: 1px solid #222222;
                font-size: 0.75rem;
                letter-spacing: 2px;
                text-transform: uppercase;
            }
        </style>
    </head>
    <body>
        <div class="product-container">
            <div class="product-image-placeholder">
                <span>Cinematic Video / Image Area</span>
            </div>
            <h1>Lumière Serumaa</h1>
            <p>A minimalist, botanical formulation designed to restore natural luminosity. <br><br><b>AUTOMATED DEPLOYMENT SUCCESSFUL.</b></p>
            <div class="badge">Live Pipeline V2</div>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)