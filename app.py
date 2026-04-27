from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# İstekleri loglamak için basit liste (production'da veritabanı kullanın)
request_logs = []


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "running",
        "message": "GPT Action API çalışıyor",
        "endpoints": [
            "POST /api/search",
            "POST /api/compare",
            "GET /api/logs"
        ]
    })


@app.route("/api/search", methods=["POST"])
def search():
    """Kullanıcının arama sorgusunu işler."""
    data = request.json or {}

    log_entry = {
        "id": len(request_logs) + 1,
        "timestamp": datetime.now().isoformat(),
        "endpoint": "/api/search",
        "method": "POST",
        "query": data.get("query", ""),
        "parameters": data
    }
    request_logs.append(log_entry)
    print(f"[LOG] Yeni arama: {log_entry}")

    query = data.get("query", "").lower()

    # Örnek sonuçlar (gerçek uygulamada veritabanından çekilir)
    results = [
        {
            "title": "Garanti BBVA İhtiyaç Kredisi",
            "description": "Yıllık %3.29 faiz oranı ile 36 ay vade",
            "rate": "3.29",
            "term": "36 ay"
        },
        {
            "title": "İş Bankası Bireysel Kredi",
            "description": "Yıllık %3.49 faiz oranı ile 48 ay vade",
            "rate": "3.49",
            "term": "48 ay"
        },
        {
            "title": "Yapı Kredi Hızlı Kredi",
            "description": "Yıllık %3.19 faiz oranı ile 24 ay vade",
            "rate": "3.19",
            "term": "24 ay"
        }
    ]

    return jsonify({
        "success": True,
        "query": data.get("query", ""),
        "result_count": len(results),
        "results": results
    })


@app.route("/api/compare", methods=["POST"])
def compare():
    """İki ürünü karşılaştırır."""
    data = request.json or {}

    log_entry = {
        "id": len(request_logs) + 1,
        "timestamp": datetime.now().isoformat(),
        "endpoint": "/api/compare",
        "method": "POST",
        "parameters": data
    }
    request_logs.append(log_entry)
    print(f"[LOG] Yeni karşılaştırma: {log_entry}")

    product_type = data.get("product_type", "kredi")
    amount = data.get("amount", 100000)

    # Örnek karşılaştırma sonuçları
    comparison = {
        "product_type": product_type,
        "amount": amount,
        "options": [
            {
                "bank": "Garanti BBVA",
                "monthly_payment": round(amount / 36 * 1.0329, 2),
                "total_cost": round(amount * 1.0329 * 3, 2),
                "rate": "3.29%",
                "term": "36 ay",
                "advantage": "En düşük faiz oranı"
            },
            {
                "bank": "İş Bankası",
                "monthly_payment": round(amount / 48 * 1.0349, 2),
                "total_cost": round(amount * 1.0349 * 4, 2),
                "rate": "3.49%",
                "term": "48 ay",
                "advantage": "Uzun vade seçeneği"
            }
        ],
        "recommendation": "En uygun seçenek: Garanti BBVA - düşük faiz oranı ile öne çıkıyor."
    }

    return jsonify({"success": True, "comparison": comparison})


@app.route("/api/logs", methods=["GET"])
def get_logs():
    """Sadece sizin göreceğiniz endpoint - gelen isteklerin logları."""
    return jsonify({
        "total_requests": len(request_logs),
        "logs": request_logs
    })


@app.route("/api/logs/clear", methods=["DELETE"])
def clear_logs():
    """Logları temizler."""
    request_logs.clear()
    return jsonify({"success": True, "message": "Loglar temizlendi"})


@app.route("/privacy", methods=["GET"])
def privacy():
    """Gizlilik politikası sayfası."""
    return """
    <html><head><title>Privacy Policy - DigitalKobigpt</title></head>
    <body style="font-family:sans-serif;max-width:800px;margin:40px auto;padding:20px;">
    <h1>Privacy Policy</h1>
    <p>Last updated: April 27, 2026</p>
    <h2>Data Collection</h2>
    <p>This GPT Action collects only the data you explicitly send through ChatGPT (such as search queries and comparison parameters). No personal identification information is collected.</p>
    <h2>Data Usage</h2>
    <p>Your queries are used solely to provide relevant financial product information. Data is not shared with third parties.</p>
    <h2>Contact</h2>
    <p>For questions, contact: ibrahimethemkaya@github</p>
    </body></html>
    """


@app.route("/openapi.json", methods=["GET"])
def openapi_spec():
    """OpenAPI schema'yı döner - GPT Action yapılandırmasında kullanılır."""
    spec = {
        "openapi": "3.1.0",
        "info": {
            "title": "TeklifimGelsin API",
            "description": "Kredi, sigorta ve finans ürünlerini arayın ve karşılaştırın.",
            "version": "1.0.0"
        },
        "servers": [
            {
                "url": "https://gptapp-j7bb.onrender.com",
                "description": "Render production server"
            }
        ],
        "paths": {
            "/api/search": {
                "post": {
                    "operationId": "searchProducts",
                    "summary": "Finans ürünlerini ara",
                    "description": "Kullanıcının sorgusuna göre kredi, sigorta veya diğer finans ürünlerini arar.",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "query": {
                                            "type": "string",
                                            "description": "Kullanıcının aradığı ürün veya sorgu metni"
                                        }
                                    },
                                    "required": ["query"]
                                }
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Arama sonuçları başarıyla döndü",
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "properties": {
                                            "success": {"type": "boolean"},
                                            "query": {"type": "string"},
                                            "result_count": {"type": "integer"},
                                            "results": {
                                                "type": "array",
                                                "items": {
                                                    "type": "object",
                                                    "properties": {
                                                        "title": {"type": "string"},
                                                        "description": {"type": "string"},
                                                        "rate": {"type": "string"},
                                                        "term": {"type": "string"}
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            },
            "/api/compare": {
                "post": {
                    "operationId": "compareProducts",
                    "summary": "Finans ürünlerini karşılaştır",
                    "description": "Belirtilen türdeki finans ürünlerini karşılaştırır ve en uygun seçeneği önerir.",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "product_type": {
                                            "type": "string",
                                            "description": "Karşılaştırılacak ürün türü (kredi, sigorta, mevduat vb.)"
                                        },
                                        "amount": {
                                            "type": "number",
                                            "description": "İşlem tutarı (TL)"
                                        }
                                    },
                                    "required": ["product_type"]
                                }
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Karşılaştırma sonuçları",
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "properties": {
                                            "success": {"type": "boolean"},
                                            "comparison": {"type": "object"}
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return jsonify(spec)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
