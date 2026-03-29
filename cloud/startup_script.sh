#!/bin/bash
# GCP Instance Template Startup Script

# Update OS and install Flask
sudo apt-get update
sudo apt-get install -y python3-flask

# Create application directory
mkdir -p /app
cd /app

# Write the Cloud Overflow web application code
cat << 'EOF' > app.py
from flask import Flask, render_template_string

app = Flask(__name__)

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Athena Books | Cloud Overflow</title>
    <style>
        body { font-family: 'Segoe UI', sans-serif; margin: 0; background-color: #f4f7f6; color: #333; }
        header { background-color: #3498db; color: white; padding: 40px; text-align: center; }
        .container { max-width: 800px; margin: 50px auto; padding: 30px; background: white; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); text-align: center; border-top: 8px solid #2ecc71; }
        .status-badge { display: inline-block; background: #2ecc71; color: white; padding: 10px 20px; border-radius: 50px; font-weight: bold; margin-bottom: 20px; }
    </style>
</head>
<body>
    <header><h1>📚 Athena Books: Cloud Burst Environment</h1></header>
    <div class="container">
        <div class="status-badge">✅ CLOUD ACTIVE</div>
        <h2>Hybrid Scaling Success!</h2>
        <p>Your local orchestrator detected a 75% CPU spike and automatically provisioned this instance in Google Cloud.</p>
        <p><strong>Status:</strong> Handling overflow traffic from On-Premise VM.</p>
    </div>
</body>
</html>
"""
@app.route('/', methods=['GET'])
def home():
    return render_template_string(html_template)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, threaded=True)
EOF

# Start the web server on Port 80
sudo python3 app.py