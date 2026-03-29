from flask import Flask, render_template_string
import multiprocessing
import time

app = Flask(__name__)

# The User Interface (HTML & CSS for the Dummy E-Commerce Store)
html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Athena Books | E-Commerce</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; background-color: #f4f7f6; color: #333; }
        header { background-color: #2c3e50; color: white; padding: 20px 50px; display: flex; justify-content: space-between; align-items: center; }
        header h1 { margin: 0; font-size: 24px; letter-spacing: 1px; }
        .nav-links { font-weight: bold; cursor: pointer; }
        .container { max-width: 1000px; margin: 40px auto; padding: 0 20px; }
        .banner { background-color: #ecf0f1; padding: 30px; border-radius: 8px; text-align: center; margin-bottom: 40px; border-left: 5px solid #3498db; }
        .products { display: flex; justify-content: space-between; gap: 20px; }
        .product-card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.05); text-align: center; flex: 1; }
        .product-icon { font-size: 40px; margin-bottom: 15px; }
        .price { color: #27ae60; font-size: 20px; font-weight: bold; margin: 15px 0; }
        .buy-btn { background-color: #34495e; color: white; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; width: 100%; transition: 0.2s;}
        .buy-btn:hover { background-color: #2c3e50;}
        
        /* Flash Sale Trigger Section */
        .admin-panel { margin-top: 50px; background: white; padding: 30px; border-radius: 8px; text-align: center; border: 2px dashed #e74c3c; }
        .flash-btn { background-color: #e74c3c; color: white; border: none; padding: 15px 30px; font-size: 18px; font-weight: bold; border-radius: 6px; cursor: pointer; transition: 0.3s; }
        .flash-btn:hover { background-color: #c0392b; }
        #status-area { margin-top: 20px; font-size: 16px; font-weight: bold; }
        .warning { color: #e74c3c; }
        .success { color: #27ae60; }
    </style>
    <script>
        function triggerFlashSale() {
            const statusArea = document.getElementById('status-area');
            statusArea.innerHTML = "<span class='warning'>🚨 Flash Sale Initiated! Sustained 60-second CPU load spiking...</span>";
            
            // Call backend to burn CPU
            fetch('/simulate-traffic')
                .then(response => response.text())
                .then(data => {
                    statusArea.innerHTML = "<span class='success'>✅ Traffic simulation complete. Auto-scaler should be engaged.</span>";
                });
        }
    </script>
</head>
<body>

    <header>
        <h1>📚 Athena Books</h1>
        <div class="nav-links">Cart (0) | Login</div>
    </header>

    <div class="container">
        <div class="banner">
            <h2>Welcome to our digital storefront!</h2>
            <p>Browse our top-rated academic texts and technical guides.</p>
        </div>

        <div class="products">
            <div class="product-card">
                <div class="product-icon">🎲</div>
                <h3>The Art of Game Theory</h3>
                <p>Strategies, recursive games, and multistage formulations.</p>
                <div class="price">₹1,299</div>
                <button class="buy-btn">Add to Cart</button>
            </div>
            <div class="product-card">
                <div class="product-icon">☁️</div>
                <h3>Cloud Microservices</h3>
                <p>Deploying distributed systems across Virtual Machines.</p>
                <div class="price">₹1,850</div>
                <button class="buy-btn">Add to Cart</button>
            </div>
            <div class="product-card">
                <div class="product-icon">🪷</div>
                <h3>Indian Philosophy</h3>
                <p>Exploring the schools of Nyāya, Bauddha, and Jaina.</p>
                <div class="price">₹950</div>
                <button class="buy-btn">Add to Cart</button>
            </div>
        </div>

        <div class="admin-panel">
            <h3>⚙️ Administrator Controls</h3>
            <p>Use this tool to simulate heavy traffic for auto-scaling demonstrations.</p>
            <button class="flash-btn" onclick="triggerFlashSale()">🚨 Simulate Flash Sale (Stress CPU)</button>
            <div id="status-area">System Status: Normal / Idle</div>
        </div>
    </div>

</body>
</html>
"""

def burn_cpu(duration_seconds=60):
    """
    Burns the CPU core continuously for exactly 'duration_seconds'.
    This prevents the process from ending too quickly before Prometheus catches it.
    """
    timeout = time.time() + duration_seconds
    while time.time() < timeout:
        # Intense math loop to keep the CPU maxed out
        count = 0
        for i in range(2, 5000):
            is_prime = True
            for j in range(2, int(i ** 0.5) + 1):
                if i % j == 0:
                    is_prime = False
                    break
            if is_prime:
                count += 1

@app.route('/', methods=['GET'])
def home():
    return render_template_string(html_template)

@app.route('/simulate-traffic', methods=['GET'])
def simulate_traffic():
    # Spawns a dedicated 60-second burn process for EVERY CPU core on your VM
    processes = []
    for _ in range(multiprocessing.cpu_count()):
        p = multiprocessing.Process(target=burn_cpu, args=(60,))
        p.start()
        processes.append(p)
            
    return "Done"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, threaded=True)