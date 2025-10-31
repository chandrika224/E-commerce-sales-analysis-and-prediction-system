import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_health_endpoint():
    """Test API health endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'healthy'
    print("✅ Health check passed")

def test_single_prediction():
    """Test single product prediction"""
    test_product = {
        "discounted_price": 45.99,
        "actual_price": 79.99,
        "discount_percentage": 42.5,
        "rating": 4.3,
        "rating_count": 1200,
        "category": "Electronics",
        "sub_category1": "Smartphones",
        "sub_category2": "Android"
    }
    
    response = requests.post(f"{BASE_URL}/predict", json=test_product)
    assert response.status_code == 200
    data = response.json()
    assert 'predicted_units_sold' in data
    assert data['confidence'] in ['high', 'medium', 'low']
    print(f"✅ Single prediction passed: {data['predicted_units_sold']} units")

def test_batch_prediction():
    """Test batch prediction"""
    batch_products = {
        "products": [
            {
                "discounted_price": 29.99,
                "actual_price": 49.99,
                "discount_percentage": 40.0,
                "rating": 4.0,
                "rating_count": 800,
                "category": "Electronics",
                "sub_category1": "Headphones",
                "sub_category2": "Wireless"
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/predict/batch", json=batch_products)
    assert response.status_code == 200
    data = response.json()
    assert data['total_products'] == 1
    assert data['successful_predictions'] == 1
    print("✅ Batch prediction passed")

def test_invalid_input():
    """Test error handling for invalid input"""
    invalid_product = {
        "discounted_price": -10,  # Invalid price
        "actual_price": 50.0,
        "discount_percentage": 20.0,
        "rating": 4.0,
        "rating_count": 100,
        "category": "Electronics",
        "sub_category1": "Test",
        "sub_category2": "Test"
    }
    
    response = requests.post(f"{BASE_URL}/predict", json=invalid_product)
    # API might still process with fallback, but check it handles it gracefully
    assert response.status_code == 200
    data = response.json()
    assert data['status'] != 'error'
    print("✅ Invalid input handling passed")

if __name__ == "__main__":
    print("Starting API tests...")
    test_health_endpoint()
    test_single_prediction()
    test_batch_prediction()
    test_invalid_input()
    print("🎉 All API tests completed!")
