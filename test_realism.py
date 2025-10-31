# test_realism.py
import requests

def test_realism_check():
    """Test the realism check endpoint directly"""
    test_products = [
        {
            "name": "Ideal Product",
            "params": {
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
            "name": "Problematic Product", 
            "params": {
                "discounted_price": 49.99,
                "actual_price": 79.99,
                "discount_percentage": 37.5,
                "rating": 2.1,
                "rating_count": 10,
                "category": "Electronics",
                "sub_category1": "Computers&Accessories",
                "sub_category2": "Accessories&Peripherals"
            }
        }
    ]
    
    for product in test_products:
        print(f"\n🧪 Testing: {product['name']}")
        print("=" * 50)
        
        response = requests.get(
            "http://localhost:8000/realism-check",
            params=product['params']
        )
        
        if response.status_code == 200:
            result = response.json()
            print("📊 Realism Analysis:")
            print(f"   Raw Model Prediction: {result.get('raw_model_prediction', 'N/A')}")
            print(f"   Fallback Prediction: {result.get('fallback_prediction', 'N/A')}")
            print(f"   Is Realistic: {result.get('is_realistic', 'N/A')}")
            print(f"   Recommended: {result.get('recommended_prediction', 'N/A')}")
            print(f"   Confidence: {result.get('confidence', 'N/A')}")
            
            # Show issues
            realism_analysis = result.get('realism_analysis', {})
            if realism_analysis.get('issue_detected'):
                print("🚨 Issues detected:")
                for issue in realism_analysis.get('potential_issues', []):
                    if issue:
                        print(f"   - {issue}")
        else:
            print(f"❌ Error: {response.status_code}")

if __name__ == "__main__":
    test_realism_check()
