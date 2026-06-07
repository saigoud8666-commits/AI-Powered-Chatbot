import requests
import json
import time

BASE_URL = "http://localhost:5000"

class ChatbotTester:
    """Test suite for the NLP Chatbot API"""
    
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.test_results = []
    
    def test_health(self):
        """Test health endpoint"""
        print("\n" + "="*60)
        print("Testing Health Endpoint")
        print("="*60)
        try:
            response = requests.get(f"{self.base_url}/health")
            print(f"Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            self.test_results.append(("Health Check", "PASSED" if response.status_code == 200 else "FAILED"))
        except Exception as e:
            print(f"Error: {e}")
            self.test_results.append(("Health Check", "FAILED"))
    
    def test_faqs(self):
        """Test FAQs endpoint"""
        print("\n" + "="*60)
        print("Testing FAQs Endpoint")
        print("="*60)
        try:
            response = requests.get(f"{self.base_url}/faqs")
            print(f"Status: {response.status_code}")
            data = response.json()
            print(f"Total FAQs: {data['total_faqs']}")
            print("Sample FAQs:")
            for faq in data['faqs'][:2]:
                print(f"  Q: {faq['question']}")
                print(f"  A: {faq['response'][:50]}...")
            self.test_results.append(("FAQs Endpoint", "PASSED" if response.status_code == 200 else "FAILED"))
        except Exception as e:
            print(f"Error: {e}")
            self.test_results.append(("FAQs Endpoint", "FAILED"))
    
    def test_chat(self):
        """Test chat endpoint with various queries"""
        print("\n" + "="*60)
        print("Testing Chat Endpoint")
        print("="*60)
        
        test_queries = [
            "How do I reset my password?",
            "What payment methods do you accept?",
            "How long does shipping take?",
            "Can I return my order?",
            "Is my data secure?",
            "Random gibberish test qwerty"
        ]
        
        passed = 0
        for query in test_queries:
            try:
                response = requests.post(
                    f"{self.base_url}/chat",
                    json={"message": query},
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"\nQuery: {query}")
                    print(f"Response: {data['bot_response'][:80]}...")
                    print(f"Confidence: {data['confidence']}%")
                    print(f"Type: {data['response_type']}")
                    passed += 1
                else:
                    print(f"Query: {query}")
                    print(f"Status: {response.status_code}")
            except Exception as e:
                print(f"Query: {query}")
                print(f"Error: {e}")
        
        self.test_results.append((f"Chat Endpoint ({passed}/{len(test_queries)})", "PASSED" if passed == len(test_queries) else "PARTIAL"))
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        
        for test_name, result in self.test_results:
            status_symbol = "✓" if result == "PASSED" else "✗" if result == "FAILED" else "◐"
            print(f"{status_symbol} {test_name}: {result}")
        
        passed = sum(1 for _, result in self.test_results if result == "PASSED")
        total = len(self.test_results)
        print(f"\nTotal: {passed}/{total} tests passed")
    
    def run_all_tests(self):
        """Run all tests"""
        print("\n" + "="*60)
        print("NLP CHATBOT API - TEST SUITE")
        print("="*60)
        
        self.test_health()
        time.sleep(0.5)
        self.test_faqs()
        time.sleep(0.5)
        self.test_chat()
        time.sleep(0.5)
        self.print_summary()


if __name__ == "__main__":
    tester = ChatbotTester()
    tester.run_all_tests()
