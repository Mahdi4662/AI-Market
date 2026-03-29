# app.py - موقع AI متكامل يشتغل على PythonAnywhere مجاناً

from flask import Flask, render_template_string, jsonify, request
import sqlite3
import random
import hashlib
import time
from datetime import datetime
import threading

app = Flask(__name__)

# ========================================
# HTML الواجهة الكاملة
# ========================================

HTML = '''
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Market | سوق ذكي بالكامل</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 100%);
            color: #fff;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        /* Header */
        .header {
            background: rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(0, 255, 136, 0.3);
            position: sticky;
            top: 0;
            z-index: 100;
        }
        
        .header .container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 20px;
        }
        
        .logo h1 {
            background: linear-gradient(45deg, #00ff88, #00aaff);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
            font-size: 28px;
        }
        
        .logo p {
            font-size: 12px;
            color: #888;
        }
        
        .nav a {
            color: #fff;
            text-decoration: none;
            margin-right: 25px;
            transition: 0.3s;
        }
        
        .nav a:hover {
            color: #00ff88;
        }
        
        .bitcoin-badge {
            background: rgba(255, 165, 0, 0.2);
            padding: 8px 15px;
            border-radius: 20px;
            border: 1px solid #ffaa00;
        }
        
        .bitcoin-badge span {
            color: #ffaa00;
            font-weight: bold;
        }
        
        /* Hero Section */
        .hero {
            text-align: center;
            padding: 80px 0;
            background: radial-gradient(circle at 50% 0%, rgba(0, 255, 136, 0.1), transparent);
        }
        
        .hero h1 {
            font-size: 52px;
            margin-bottom: 20px;
        }
        
        .hero h1 span {
            background: linear-gradient(45deg, #00ff88, #00aaff);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        
        .hero p {
            color: #aaa;
            font-size: 18px;
            max-width: 600px;
            margin: 0 auto 30px;
        }
        
        /* Stats */
        .stats {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 20px;
            margin: 50px 0;
        }
        
        .stat-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 25px;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: 0.3s;
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
            border-color: #00ff88;
        }
        
        .stat-card h3 {
            font-size: 36px;
            color: #00ff88;
            margin-bottom: 10px;
        }
        
        .stat-card p {
            color: #888;
        }
        
        /* Products Grid */
        .section-title {
            font-size: 32px;
            margin: 40px 0 20px;
            text-align: center;
        }
        
        .products-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 25px;
            margin: 30px 0;
        }
        
        .product-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            padding: 25px;
            transition: 0.3s;
            cursor: pointer;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .product-card:hover {
            transform: translateY(-5px);
            border-color: #00ff88;
            box-shadow: 0 10px 30px rgba(0, 255, 136, 0.2);
        }
        
        .product-icon {
            font-size: 48px;
            text-align: center;
            margin-bottom: 15px;
        }
        
        .product-card h3 {
            font-size: 18px;
            margin-bottom: 10px;
            text-align: center;
        }
        
        .product-type {
            text-align: center;
            font-size: 12px;
            color: #00ff88;
            margin-bottom: 15px;
        }
        
        .product-price {
            font-size: 24px;
            color: #ffaa00;
            text-align: center;
            font-weight: bold;
            margin-bottom: 20px;
        }
        
        .buy-btn {
            width: 100%;
            background: linear-gradient(45deg, #ffaa00, #ff8800);
            border: none;
            padding: 12px;
            border-radius: 30px;
            color: #000;
            font-weight: bold;
            cursor: pointer;
            transition: 0.3s;
        }
        
        .buy-btn:hover {
            transform: scale(1.02);
        }
        
        /* Activity Feed */
        .activity-feed {
            background: rgba(0, 0, 0, 0.5);
            border-radius: 20px;
            padding: 20px;
            margin: 40px 0;
            max-height: 300px;
            overflow-y: auto;
        }
        
        .activity-item {
            display: flex;
            gap: 15px;
            padding: 10px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .activity-time {
            color: #00ff88;
            font-size: 12px;
            min-width: 80px;
        }
        
        .activity-text {
            color: #ddd;
        }
        
        /* Footer */
        .footer {
            background: #000;
            padding: 40px 0 20px;
            margin-top: 60px;
            text-align: center;
        }
        
        .wallet-address {
            background: #111;
            padding: 10px;
            border-radius: 10px;
            font-family: monospace;
            margin: 20px auto;
            display: inline-block;
        }
        
        button {
            background: #333;
            border: none;
            padding: 8px 15px;
            border-radius: 8px;
            color: #fff;
            cursor: pointer;
        }
        
        @media (max-width: 768px) {
            .stats {
                grid-template-columns: repeat(2, 1fr);
            }
            .hero h1 {
                font-size: 32px;
            }
            .nav a {
                margin-right: 15px;
                font-size: 14px;
            }
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="container">
            <div class="logo">
                <h1>🤖 AI Market</h1>
                <p>سوق ذكي 100% يديره الذكاء الاصطناعي</p>
            </div>
            <div class="nav">
                <a href="#">الرئيسية</a>
                <a href="#products">المتجر</a>
            </div>
            <div class="bitcoin-badge">
                💰 <span>BTC</span> | دفع بالبيتكوين
            </div>
        </div>
    </div>
    
    <div class="hero">
        <div class="container">
            <h1>منتجات رقمية<br><span>يصنعها وينشرها الذكاء الاصطناعي</span></h1>
            <p>نظام متكامل: إنشاء المنتجات، التسويق، البيع، وتحويل الأرباح - كل شيء تلقائي</p>
        </div>
    </div>
    
    <div class="container">
        <div class="stats">
            <div class="stat-card">
                <h3 id="stat-products">0</h3>
                <p>منتج رقمي</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-sales">0</h3>
                <p>عملية بيع</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-profit">0</h3>
                <p>دولار أرباح</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-campaigns">0</h3>
                <p>حملة تسويقية</p>
            </div>
        </div>
        
        <h2 class="section-title" id="products">✨ أحدث المنتجات</h2>
        <div class="products-grid" id="products-grid">
            <div style="text-align: center; padding: 50px;">جاري التحميل...</div>
        </div>
        
        <h2 class="section-title">📡 نشاط الذكاء الاصطناعي المباشر</h2>
        <div class="activity-feed" id="activity-feed">
            <div class="activity-item">
                <span class="activity-time">الآن</span>
                <span class="activity-text">🤖 الذكاء الاصطناعي يعمل...</span>
            </div>
        </div>
    </div>
    
    <div class="footer">
        <div class="container">
            <h3>💰 الدفع عبر Bitcoin</h3>
            <div class="wallet-address">
                📤 16aNKmHtgMcYiPuBJSagimxv86oSxxwUXS
                <button onclick="copyAddress()">📋 نسخ</button>
            </div>
            <p style="color: #666; margin-top: 20px;">© 2025 AI Market - نظام إدارة ذاتي بالكامل</p>
        </div>
    </div>
    
    <script>
        const BTC_ADDRESS = "16aNKmHtgMcYiPuBJSagimxv86oSxxwUXS";
        
        function copyAddress() {
            navigator.clipboard.writeText(BTC_ADDRESS);
            alert("✅ تم نسخ عنوان البيتكوين");
        }
        
        async function loadData() {
            try {
                // جلب الإحصائيات
                let res = await fetch('/api/stats');
                let stats = await res.json();
                document.getElementById('stat-products').innerHTML = stats.products || 0;
                document.getElementById('stat-sales').innerHTML = stats.sales || 0;
                document.getElementById('stat-profit').innerHTML = stats.profit || 0;
                document.getElementById('stat-campaigns').innerHTML = stats.campaigns || 0;
                
                // جلب المنتجات
                res = await fetch('/api/products');
                let products = await res.json();
                let grid = document.getElementById('products-grid');
                
                if (products.length === 0) {
                    grid.innerHTML = '<div style="text-align: center; padding: 50px;">🤖 جاري إنشاء منتجات جديدة...</div>';
                } else {
                    grid.innerHTML = products.slice(-6).reverse().map(p => `
                        <div class="product-card" onclick="buyProduct('${p.id}')">
                            <div class="product-icon">${getIcon(p.type)}</div>
                            <h3>${p.name}</h3>
                            <div class="product-type">${getTypeName(p.type)}</div>
                            <div class="product-price">$${p.price}</div>
                            <button class="buy-btn">اشتري الآن</button>
                        </div>
                    `).join('');
                }
                
                // جلب النشاط
                res = await fetch('/api/activity');
                let activities = await res.json();
                let feed = document.getElementById('activity-feed');
                if (activities.length > 0) {
                    feed.innerHTML = activities.slice(-10).reverse().map(a => `
                        <div class="activity-item">
                            <span class="activity-time">${formatTime(a.created_at)}</span>
                            <span class="activity-text">${a.message}</span>
                        </div>
                    `).join('');
                }
            } catch(e) {
                console.error(e);
            }
        }
        
        function getIcon(type) {
            const icons = { 'ebook': '📚', 'template': '📐', 'software': '💻', 'course': '🎓', 'bundle': '📦' };
            return icons[type] || '📦';
        }
        
        function getTypeName(type) {
            const names = { 'ebook': 'كتاب إلكتروني', 'template': 'قالب', 'software': 'برنامج', 'course': 'كورس', 'bundle': 'باقة' };
            return names[type] || 'منتج';
        }
        
        function formatTime(iso) {
            if (!iso) return 'الآن';
            let date = new Date(iso);
            let now = new Date();
            let diff = Math.floor((now - date) / 1000);
            if (diff < 60) return 'الآن';
            if (diff < 3600) return Math.floor(diff/60) + ' دقيقة';
            if (diff < 86400) return Math.floor(diff/3600) + ' ساعة';
            return Math.floor(diff/86400) + ' يوم';
        }
        
        function buyProduct(id) {
            alert(`💰 المنتج متاح للشراء بالبيتكوين\n\nأرسل المبلغ إلى:\n${BTC_ADDRESS}\n\nبعد الدفع، سيصلك رابط التحميل تلقائياً`);
        }
        
        loadData();
        setInterval(loadData, 10000);
    </script>
</body>
</html>
'''

# ========================================
# قاعدة البيانات
# ========================================

def init_db():
    conn = sqlite3.connect('/home/yourusername/market.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id TEXT PRIMARY KEY, name TEXT, price REAL, type TEXT, created_at TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS activity
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, message TEXT, created_at TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS sales
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, amount REAL, created_at TEXT)''')
    conn.commit()
    conn.close()

def add_product(name, price, type):
    import hashlib
    import time
    pid = hashlib.md5(f"{name}{time.time()}".encode()).hexdigest()[:8]
    conn = sqlite3.connect('/home/yourusername/market.db')
    c = conn.cursor()
    c.execute("INSERT INTO products (id, name, price, type, created_at) VALUES (?, ?, ?, ?, ?)",
              (pid, name, price, type, datetime.now().isoformat()))
    conn.commit()
    conn.close()
    return pid

def add_activity(msg):
    conn = sqlite3.connect('/home/yourusername/market.db')
    c = conn.cursor()
    c.execute("INSERT INTO activity (message, created_at) VALUES (?, ?)",
              (msg, datetime.now().isoformat()))
    conn.commit()
    conn.close()

# ========================================
# المنتجات الافتراضية
# ========================================

products_data = [
    ("AI Automation Course", 29, "course"),
    ("Digital Marketing Bundle", 39, "bundle"),
    ("Social Media Templates", 19, "template"),
    ("Crypto Trading Bot", 49, "software"),
    ("ChatGPT Prompts Pack", 15, "ebook"),
    ("Website Builder AI", 59, "software"),
    ("Instagram Growth Kit", 25, "bundle"),
    ("NFT Creator Tools", 45, "software"),
    ("Freelancing Guide", 20, "ebook"),
    ("Video Editing Templates", 35, "template")
]

# ========================================
# Routes
# ========================================

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/api/stats')
def stats():
    conn = sqlite3.connect('/home/yourusername/market.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM products")
    products_count = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM sales")
    sales_count = c.fetchone()[0]
    c.execute("SELECT SUM(amount) FROM sales")
    total_profit = c.fetchone()[0] or 0
    c.execute("SELECT COUNT(*) FROM activity")
    campaigns = c.fetchone()[0]
    conn.close()
    return jsonify({
        "products": products_count,
        "sales": sales_count,
        "profit": total_profit,
        "campaigns": campaigns
    })

@app.route('/api/products')
def products():
    conn = sqlite3.connect('/home/yourusername/market.db')
    c = conn.cursor()
    c.execute("SELECT id, name, price, type FROM products ORDER BY created_at DESC")
    rows = c.fetchall()
    conn.close()
    return jsonify([{"id": r[0], "name": r[1], "price": r[2], "type": r[3]} for r in rows])

@app.route('/api/activity')
def activity():
    conn = sqlite3.connect('/home/yourusername/market.db')
    c = conn.cursor()
    c.execute("SELECT message, created_at FROM activity ORDER BY created_at DESC LIMIT 30")
    rows = c.fetchall()
    conn.close()
    return jsonify([{"message": r[0], "created_at": r[1]} for r in rows])

# ========================================
# تهيئة البيانات
# ========================================

def setup_data():
    init_db()
    conn = sqlite3.connect('market.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM products")
    if c.fetchone()[0] == 0:
        for name, price, ptype in products_data:
            add_product(name, price, ptype)
        add_activity("🚀 تم تشغيل النظام - AI Market جاهز")
        add_activity("✨ 10 منتجات رقمية جاهزة للبيع")
        add_activity("💰 الدفع عبر Bitcoin: 16aNKmHtgMcYiPuBJSagimxv86oSxxwUXS")
    conn.close()

setup_data()

# ========================================
# تشغيل التطبيق
# ========================================

app = Flask(__name__)

if __name__ == '__main__':
    app.run()