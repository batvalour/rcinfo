# app.py
from flask import Flask, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

# ===============================================
# API MADE BY THON @wasthon
# ===============================================
PUC_API = "https://gtplay.in/API/vehicle_challan_info/puc_info.php"
CHALLAN_API = "https://gtplay.in/API/vehicle_challan_info/testapi.php"

# Headers
HEADERS_PUC = {
    "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 14; 23124RN87I Build/UP1A.231005.007)",
    "Accept-Encoding": "gzip",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"
}

HEADERS_CHALLAN = {
    "User-Agent": "okhttp/5.1.0",
    "Content-Type": "application/x-www-form-urlencoded"
}

# ===============================================
#  API MADE BY THON @wasthon
# ===============================================
def get_clean_data(response):
    try:
        json_resp = response.json()
        if json_resp.get("status") and "data" in json_resp:
            return json_resp["data"]
        else:
            return {"error": "Invalid or empty response"}
    except:
        return {"error": "Failed to parse JSON", "raw": response.text[:200]}

# ===============================================
# API MADE BY THON @wasthon
# ===============================================
@app.route("/vehicle_info", methods=["GET", "POST"])
def vehicle_info():
    vehicle_no = request.args.get("vehicle_no") or request.form.get("vehicle_no")
    
    if not vehicle_no:
        return jsonify({
            "status": False,
            "error": "vehicle_no is required",
            "credit": "@wasthon"
        }), 400

    vehicle_no = vehicle_no.strip().upper()
    result = {
        "status": True,
        "vehicle_no": vehicle_no,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "credit": "@wasthon"
    }

    # === Fetch Challan Info ===
    try:
        resp = requests.post(CHALLAN_API, headers=HEADERS_CHALLAN, data={"vehicle_no": vehicle_no}, timeout=15)
        result["challan_info"] = get_clean_data(resp)
    except:
        result["challan_info"] = {"error": "Challan API unreachable"}
    try:
        resp = requests.post(PUC_API, headers=HEADERS_PUC, data={"vehicle_no": vehicle_no}, timeout=15)
        result["puc_info"] = get_clean_data(resp)
    except:
        result["puc_info"] = {"error": "PUC API unreachable"}

    return jsonify(result)

# ===============================================
#  API MADE BY THON @wasthon
# ===============================================
@app.route("/health")
def health():
    return jsonify({
        "status": "LIVE",
        "credit": "@wasthon",
        "time": datetime.now().isoformat()
    })

# ===============================================
#  API MADE BY THON @wasthon
# ===============================================
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════╗
║   VEHICLE INFO API - @wasthon      ║
║   JOIN @wasthon • ADVANCE INFO API ║
╚═══════════════════════════════════════════╝
    """)
    app.run(host="0.0.0.0", port=5000, debug=False)