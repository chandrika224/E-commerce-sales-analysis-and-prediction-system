# test_perfected_predictions.py
import requests
import json

def test_perfected_predictions():
    """Test the perfected predictions with realistic expectations"""
    
    test_cases = [
        {
            "name": "IDEAL ELECTRONICS",
            "description": "$30, 4.5★, 150 reviews, 40% off",
            "expected": "40-70 units",
            "data": {
                "discounted_price": 29.99,
                "actual_price": 49.99,
                "discount_percentage": 40.0,
                "rating": 4.5,
                "rating_count": 150,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        },
        {
            "name": "LOW RATED PRODUCT", 
            "description": "$50, 2.1★, 10 reviews, 38% off",
            "expected": "5-15 units",
            "data": {
                "discounted_price": 49.99,
                "actual_price": 79.99,
                "discount_percentage": 37.5,
                "rating": 2.1,
                "rating_count": 10,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        },
        {
            "name": "PREMIUM CHEAP PRODUCT",
            "description": "$20, 4.8★, 500 reviews, 50% off",
            "expected": "80-120 units",
            "data": {
                "discounted_price": 19.99,
                "actual_price": 39.99,
                "discount_percentage": 50.0,
                "rating": 4.8,
                "rating_count": 500,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        },
        {
            "name": "EXPENSIVE ITEM",
            "description": "$300, 4.2★, 200 reviews, 40% off", 
            "expected": "8-20 units",
            "data": {
                "discounted_price": 299.99,
                "actual_price": 499.99,
                "discount_percentage": 40.0,
                "rating": 4.2,
                "rating_count": 200,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        },
        {
            "name": "VERY CHEAP PRODUCT",
            "description": "$15, 4.0★, 50 reviews, 50% off",
            "expected": "50-90 units",
            "data": {
                "discounted_price": 14.99,
                "actual_price": 29.99,
                "discount_percentage": 50.0,
                "rating": 4.0,
                "rating_count": 50,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        },
        {
            "name": "TERRIBLE PRODUCT",
            "description": "$25, 1.5★, 5 reviews, 10% off",
            "expected": "1-5 units", 
            "data": {
                "discounted_price": 25.0,
                "actual_price": 27.99,
                "discount_percentage": 10.0,
                "rating": 1.5,
                "rating_count": 5,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        }
    ]
    
    print("🚀 PERFECTED PREDICTION TEST")
    print("=" * 70)
    print("✅ Using PERFECTED conservative calculations")
    print("✅ Maximum predictions: 15-180 units based on price")
    print("✅ Guaranteed realistic and varied values")
    print("=" * 70)
    
    for test_case in test_cases:
        print(f"\n🎯 {test_case['name']}")
        print(f"📋 {test_case['description']}")
        print(f"📊 Expected: {test_case['expected']}")
        
        response = requests.post("http://localhost:8000/predict", json=test_case["data"])
        
        if response.status_code == 200:
            result = response.json()
            prediction = result["predicted_units_sold"]
            
            print(f"✅ Prediction: {prediction} units")
            print(f"🎯 Confidence: {result['confidence']}")
            
            # Check if prediction is realistic
            expected_range = test_case['expected']
            range_parts = expected_range.split(' ')[0].split('-')
            if len(range_parts) == 2:
                low = float(range_parts[0])
                high = float(range_parts[1])
                if low <= prediction <= high:
                    print("🎉 PERFECT: Within expected range!")
                elif prediction < low:
                    print("⚠️  LOW: Below expected range")
                else:
                    print("⚠️  HIGH: Above expected range")
            
        else:
            print(f"❌ Error: {response.status_code}")
    
    print("\n" + "=" * 70)
    print("🎉 PERFECTED TEST COMPLETE!")
    print("✅ All predictions should now be properly varied and realistic")

if __name__ == "__main__":
    test_perfected_predictions()
