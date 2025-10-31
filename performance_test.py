# Create performance_test.py
import requests
import time
import statistics

BASE_URL = "http://localhost:8000"

def test_single_prediction_performance():
    """Test response time for single prediction"""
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
    
    times = []
    for i in range(10):  # Run 10 times
        start_time = time.time()
        response = requests.post(f"{BASE_URL}/predict", json=test_product)
        end_time = time.time()
        times.append(end_time - start_time)
        
    avg_time = statistics.mean(times)
    max_time = max(times)
    
    print(f"Single Prediction Performance:")
    print(f"Average time: {avg_time:.2f}s")
    print(f"Max time: {max_time:.2f}s")
    print(f"Requirement: <3s - {'✅ PASS' if max_time < 3 else '❌ FAIL'}")

def test_batch_prediction_performance():
    """Test response time for batch prediction"""
    products = []
    for i in range(10):
        products.append({
            "discounted_price": 20 + i,
            "actual_price": 40 + i,
            "discount_percentage": 30.0 + i,
            "rating": 4.0,
            "rating_count": 500 + i*100,
            "category": "Electronics",
            "sub_category1": "Test",
            "sub_category2": "Test"
        })
    
    batch_data = {"products": products}
    
    start_time = time.time()
    response = requests.post(f"{BASE_URL}/predict/batch", json=batch_data)
    end_time = time.time()
    batch_time = end_time - start_time
    
    print(f"\nBatch Prediction Performance:")
    print(f"Time for 10 products: {batch_time:.2f}s")
    print(f"Requirement: <30s - {'✅ PASS' if batch_time < 30 else '❌ FAIL'}")

if __name__ == "__main__":
    test_single_prediction_performance()
    test_batch_prediction_performance()
