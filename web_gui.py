from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)
API_URL = "http://localhost:8000"

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Amazon Sales Predictor</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
            .form-group { margin: 15px 0; }
            label { display: block; margin-bottom: 5px; font-weight: bold; }
            input, select { width: 100%; padding: 8px; margin: 5px 0; }
            button { background: #007bff; color: white; padding: 10px 20px; border: none; cursor: pointer; }
            .result { background: #f8f9fa; padding: 15px; margin: 20px 0; border-radius: 5px; }
        </style>
    </head>
    <body>
        <h1>Amazon Sales Predictor</h1>
        
        <form id="predictionForm">
            <div class="form-group">
                <label>Discounted Price ($):</label>
                <input type="number" step="0.01" name="discounted_price" value="45.99" required>
            </div>
            
            <div class="form-group">
                <label>Actual Price ($):</label>
                <input type="number" step="0.01" name="actual_price" value="79.99" required>
            </div>
            
            <div class="form-group">
                <label>Discount Percentage:</label>
                <input type="number" step="0.01" name="discount_percentage" value="0.375" required>
            </div>
            
            <div class="form-group">
                <label>Rating (1-5):</label>
                <input type="number" step="0.1" name="rating" value="4.3" min="1" max="5" required>
            </div>
            
            <div class="form-group">
                <label>Rating Count:</label>
                <input type="number" name="rating_count" value="1200" required>
            </div>
            
            <div class="form-group">
                <label>Category:</label>
                <select name="category">
                    <option value="Electronics">Electronics</option>
                    <option value="Books">Books</option>
                    <option value="Home & Kitchen">Home & Kitchen</option>
                    <option value="Clothing">Clothing</option>
                </select>
            </div>
            
            <div class="form-group">
                <label>Sub-Category 1:</label>
                <input type="text" name="sub_category1" value="Smartphones" required>
            </div>
            
            <div class="form-group">
                <label>Sub-Category 2:</label>
                <input type="text" name="sub_category2" value="Android" required>
            </div>
            
            <button type="submit">Predict Sales</button>
        </form>
        
        <div id="result" class="result" style="display:none;"></div>
        
        <script>
            document.getElementById('predictionForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const formData = new FormData(this);
                const data = Object.fromEntries(formData);
                
                // Convert number fields
                data.discounted_price = parseFloat(data.discounted_price);
                data.actual_price = parseFloat(data.actual_price);
                data.discount_percentage = parseFloat(data.discount_percentage);
                data.rating = parseFloat(data.rating);
                data.rating_count = parseInt(data.rating_count);
                
                try {
                    const response = await fetch('/predict', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(data)
                    });
                    
                    const result = await response.json();
                    
                    document.getElementById('result').innerHTML = `
                        <h3>Prediction Results</h3>
                        <p><strong>Predicted Units Sold:</strong> ${result.predicted_units_sold}</p>
                        <p><strong>Confidence:</strong> ${result.confidence}</p>
                        <p><strong>Status:</strong> ${result.status}</p>
                    `;
                    document.getElementById('result').style.display = 'block';
                    
                } catch (error) {
                    alert('Error: ' + error.message);
                }
            });
        </script>
    </body>
    </html>
    '''

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        response = requests.post(f"{API_URL}/predict", json=data)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
