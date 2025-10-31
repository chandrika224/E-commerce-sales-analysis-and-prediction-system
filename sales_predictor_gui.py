import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
import json
import threading
from datetime import datetime

class SalesPredictorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Amazon Sales Predictor Pro")
        self.root.geometry("750x850")
        self.root.configure(bg='#f5f6fa')
        
        # API base URL
        self.api_url = "http://localhost:8000"
        self.model_loaded = False
        
        # Category data structure based on your actual dataset
        self.categories_data = {
            "Electronics": {
                "sub_categories1": ["Computers&Accessories", "Home&Kitchen", "WearableTechnology"],
                "sub_categories2": {
                    "Computers&Accessories": ["Accessories&Peripherals", "Laptops", "Desktops"],
                    "Home&Kitchen": ["Kitchen&HomeAppliances", "HomeDecor"],
                    "WearableTechnology": ["SmartWatches", "FitnessTrackers"]
                }
            },
            "Home&Kitchen": {
                "sub_categories1": ["Kitchen&HomeAppliances", "HomeDecor", "Furniture"],
                "sub_categories2": {
                    "Kitchen&HomeAppliances": ["SmallKitchenAppliances", "LargeAppliances"],
                    "HomeDecor": ["WallArt", "Clocks"],
                    "Furniture": ["LivingRoom", "Bedroom"]
                }
            },
            "Computers&Accessories": {
                "sub_categories1": ["Accessories&Peripherals", "Laptops", "Desktops"],
                "sub_categories2": {
                    "Accessories&Peripherals": ["Cables&Accessories", "Keyboards", "Mice"],
                    "Laptops": ["GamingLaptops", "BusinessLaptops"],
                    "Desktops": ["GamingDesktops", "Workstations"]
                }
            }
        }
        
        # Style configuration
        self.setup_styles()
        self.create_widgets()
        self.check_api_status()
        
    def setup_styles(self):
        """Configure custom styles for widgets"""
        style = ttk.Style()
        style.configure('Title.TLabel', font=('Arial', 18, 'bold'), background='#f5f6fa', foreground='#2c3e50')
        style.configure('Section.TLabelframe', font=('Arial', 11, 'bold'), background='#f5f6fa')
        
    def create_widgets(self):
        # Header with status
        header_frame = tk.Frame(self.root, bg='#34495e', height=80)
        header_frame.pack(fill='x', padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="🚀 Amazon Sales Prediction Pro", 
            font=("Arial", 20, "bold"),
            bg='#34495e',
            fg='white'
        )
        title_label.pack(side='left', padx=20, pady=20)
        
        # Status indicator
        self.status_indicator = tk.Label(
            header_frame,
            text="●",
            font=("Arial", 24),
            bg='#34495e',
            fg='#e74c3c'  # Red for disconnected
        )
        self.status_indicator.pack(side='right', padx=20, pady=20)
        
        self.status_label = tk.Label(
            header_frame,
            text="Checking API...",
            font=("Arial", 10),
            bg='#34495e',
            fg='white'
        )
        self.status_label.pack(side='right', padx=5, pady=20)
        
        # Main container with notebook for tabs
        main_container = ttk.Notebook(self.root)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Single Prediction Tab
        self.single_tab = ttk.Frame(main_container)
        main_container.add(self.single_tab, text='📊 Single Prediction')
        
        # Batch Prediction Tab
        self.batch_tab = ttk.Frame(main_container)
        main_container.add(self.batch_tab, text='📈 Batch Prediction')
        
        # Create tabs content
        self.create_single_prediction_tab()
        self.create_batch_prediction_tab()
        
        # Footer
        footer_frame = tk.Frame(self.root, bg='#ecf0f1', height=30)
        footer_frame.pack(fill='x', side='bottom')
        footer_frame.pack_propagate(False)
        
        self.footer_label = tk.Label(
            footer_frame,
            text="Ready to predict sales...",
            font=("Arial", 9),
            bg='#ecf0f1',
            fg='#7f8c8d'
        )
        self.footer_label.pack(side='left', padx=10, pady=5)
        
        version_label = tk.Label(
            footer_frame,
            text="v2.0 • Amazon Sales Predictor",
            font=("Arial", 8),
            bg='#ecf0f1',
            fg='#95a5a6'
        )
        version_label.pack(side='right', padx=10, pady=5)
    
    def create_single_prediction_tab(self):
        """Create the single prediction tab"""
        # Product Information Section
        info_frame = ttk.LabelFrame(self.single_tab, text="📦 Product Details", style='Section.TLabelframe')
        info_frame.pack(fill='x', pady=10, padx=10)
        
        # Price inputs
        self.create_input_field(info_frame, "Discounted Price ($):", "discounted_price", 0, 45.99)
        self.create_input_field(info_frame, "Actual Price ($):", "actual_price", 1, 79.99)
        self.create_input_field(info_frame, "Discount Percentage (%):", "discount_percentage", 2, 42.5)
        self.create_input_field(info_frame, "Rating (1-5):", "rating", 3, 4.3)
        self.create_input_field(info_frame, "Rating Count:", "rating_count", 4, 1200)
        
        # Category inputs
        tk.Label(info_frame, text="Category:", bg='#f5f6fa', font=("Arial", 9, "bold")).grid(row=5, column=0, sticky='w', padx=10, pady=8)
        self.category_var = tk.StringVar(value="Electronics")
        self.category_combo = ttk.Combobox(info_frame, textvariable=self.category_var, width=42, font=("Arial", 9))
        self.category_combo['values'] = list(self.categories_data.keys())
        self.category_combo.grid(row=5, column=1, padx=10, pady=8, sticky='ew')
        self.category_combo.bind('<<ComboboxSelected>>', self.on_category_change)
        
        tk.Label(info_frame, text="Sub-Category 1:", bg='#f5f6fa', font=("Arial", 9, "bold")).grid(row=6, column=0, sticky='w', padx=10, pady=8)
        self.sub_category1_var = tk.StringVar(value="Computers&Accessories")
        self.sub_cat1_combo = ttk.Combobox(info_frame, textvariable=self.sub_category1_var, width=42, font=("Arial", 9))
        self.sub_cat1_combo.grid(row=6, column=1, padx=10, pady=8, sticky='ew')
        self.sub_cat1_combo.bind('<<ComboboxSelected>>', self.on_subcategory1_change)
        
        tk.Label(info_frame, text="Sub-Category 2:", bg='#f5f6fa', font=("Arial", 9, "bold")).grid(row=7, column=0, sticky='w', padx=10, pady=8)
        self.sub_category2_var = tk.StringVar(value="Accessories&Peripherals")
        self.sub_cat2_combo = ttk.Combobox(info_frame, textvariable=self.sub_category2_var, width=42, font=("Arial", 9))
        self.sub_cat2_combo.grid(row=7, column=1, padx=10, pady=8, sticky='ew')
        
        # Initialize category dropdowns
        self.update_subcategory1_dropdown()
        self.update_subcategory2_dropdown()
        
        # Buttons frame
        button_frame = tk.Frame(self.single_tab, bg='#f5f6fa')
        button_frame.pack(pady=15)
        
        # Predict button
        self.predict_btn = tk.Button(
            button_frame, 
            text="🎯 Predict Sales", 
            command=self.predict_sales,
            bg='#3498db',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=25,
            pady=12,
            width=15,
            state='disabled'
        )
        self.predict_btn.pack(side='left', padx=8)
        
        # Clear button
        clear_btn = tk.Button(
            button_frame, 
            text="🗑️ Clear", 
            command=self.clear_fields,
            bg='#e74c3c',
            fg='white',
            font=("Arial", 10),
            padx=20,
            pady=12,
            width=12
        )
        clear_btn.pack(side='left', padx=8)
        
        # Results Section
        results_frame = ttk.LabelFrame(self.single_tab, text="📈 Prediction Results", style='Section.TLabelframe')
        results_frame.pack(fill='both', expand=True, pady=10, padx=10)
        
        # Results text area with scrollbar
        results_container = tk.Frame(results_frame)
        results_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.results_text = scrolledtext.ScrolledText(
            results_container, 
            height=12, 
            width=80,
            font=("Consolas", 10),
            bg='#f8f9fa',
            relief='solid',
            borderwidth=1,
            wrap=tk.WORD
        )
        self.results_text.pack(fill='both', expand=True)
        
        # Initial message
        self.results_text.insert(1.0, "👋 Welcome to Amazon Sales Predictor!\n\n"
                                    "• API status is checked automatically\n"
                                    "• Fill in product details\n"
                                    "• Click 'Predict Sales' for AI-powered sales forecast\n\n"
                                    "💡 Ensure the API server is running on http://localhost:8000")
        self.results_text.config(state='disabled')
    
    def create_batch_prediction_tab(self):
        """Create the batch prediction tab"""
        # Batch input section
        batch_frame = ttk.LabelFrame(self.batch_tab, text="📋 Batch Product Data", style='Section.TLabelframe')
        batch_frame.pack(fill='both', expand=True, pady=10, padx=10)
        
        # Instructions
        instructions = tk.Label(
            batch_frame,
            text="Enter product data in JSON format (list of products):",
            font=("Arial", 9, "bold"),
            bg='#f5f6fa',
            justify='left'
        )
        instructions.pack(anchor='w', padx=10, pady=5)
        
        # Example JSON with updated categories
        example_json = '''[
    {
        "discounted_price": 45.99,
        "actual_price": 79.99,
        "discount_percentage": 42.5,
        "rating": 4.3,
        "rating_count": 1200,
        "category": "Electronics",
        "sub_category1": "Computers&Accessories",
        "sub_category2": "Accessories&Peripherals"
    },
    {
        "discounted_price": 29.99,
        "actual_price": 49.99,
        "discount_percentage": 40.0,
        "rating": 4.0,
        "rating_count": 800,
        "category": "Home&Kitchen",
        "sub_category1": "Kitchen&HomeAppliances",
        "sub_category2": "SmallKitchenAppliances"
    }
]'''
        
        # JSON input area
        json_frame = tk.Frame(batch_frame, bg='#f5f6fa')
        json_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.json_input = scrolledtext.ScrolledText(
            json_frame,
            height=15,
            font=("Consolas", 9),
            wrap=tk.NONE
        )
        self.json_input.pack(fill='both', expand=True, side='left')
        self.json_input.insert(1.0, example_json)
        
        # Batch buttons
        batch_btn_frame = tk.Frame(batch_frame, bg='#f5f6fa')
        batch_btn_frame.pack(fill='x', pady=10)
        
        self.batch_predict_btn = tk.Button(
            batch_btn_frame,
            text="🚀 Predict Batch",
            command=self.predict_batch,
            bg='#27ae60',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20,
            pady=10,
            state='disabled'
        )
        self.batch_predict_btn.pack(side='left', padx=5)
        
        clear_batch_btn = tk.Button(
            batch_btn_frame,
            text="Clear JSON",
            command=self.clear_batch,
            bg='#e67e22',
            fg='white',
            font=("Arial", 10),
            padx=20,
            pady=10
        )
        clear_batch_btn.pack(side='left', padx=5)
        
        validate_json_btn = tk.Button(
            batch_btn_frame,
            text="Validate JSON",
            command=self.validate_json,
            bg='#3498db',
            fg='white',
            font=("Arial", 10),
            padx=20,
            pady=10
        )
        validate_json_btn.pack(side='left', padx=5)
        
        # Batch results
        batch_results_frame = ttk.LabelFrame(self.batch_tab, text="📊 Batch Results", style='Section.TLabelframe')
        batch_results_frame.pack(fill='both', expand=True, pady=10, padx=10)
        
        self.batch_results = scrolledtext.ScrolledText(
            batch_results_frame,
            height=10,
            font=("Consolas", 9),
            wrap=tk.WORD,
            state='disabled'
        )
        self.batch_results.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_input_field(self, parent, label, field_name, row, default_value):
        """Helper function to create input fields"""
        tk.Label(parent, text=label, bg='#f5f6fa', font=("Arial", 9, "bold")).grid(row=row, column=0, sticky='w', padx=10, pady=8)
        
        if field_name == "discount_percentage":
            # Convert to percentage for display
            default_value = default_value * 100
        
        var = tk.DoubleVar(value=default_value)
        setattr(self, f"{field_name}_var", var)
        
        entry = tk.Entry(parent, textvariable=var, width=25, font=("Arial", 9))
        entry.grid(row=row, column=1, padx=10, pady=8, sticky='w')
        
        return entry
    
    def on_category_change(self, event):
        """Update sub-category 1 when category changes"""
        self.update_subcategory1_dropdown()
        self.sub_category1_var.set("")  # Clear previous selection
        self.sub_category2_var.set("")  # Clear sub-category 2
    
    def on_subcategory1_change(self, event):
        """Update sub-category 2 when sub-category 1 changes"""
        self.update_subcategory2_dropdown()
        self.sub_category2_var.set("")  # Clear previous selection
    
    def update_subcategory1_dropdown(self):
        """Update sub-category 1 dropdown based on selected category"""
        category = self.category_var.get()
        if category in self.categories_data:
            self.sub_cat1_combo['values'] = self.categories_data[category]["sub_categories1"]
            if self.sub_cat1_combo['values']:
                self.sub_category1_var.set(self.sub_cat1_combo['values'][0])
    
    def update_subcategory2_dropdown(self):
        """Update sub-category 2 dropdown based on selected sub-category 1"""
        category = self.category_var.get()
        sub_category1 = self.sub_category1_var.get()
        
        if (category in self.categories_data and 
            sub_category1 in self.categories_data[category]["sub_categories2"]):
            self.sub_cat2_combo['values'] = self.categories_data[category]["sub_categories2"][sub_category1]
            if self.sub_cat2_combo['values']:
                self.sub_category2_var.set(self.sub_cat2_combo['values'][0])
        else:
            self.sub_cat2_combo['values'] = []
            self.sub_category2_var.set("")
    
    def check_api_status(self):
        """Check API status in background thread"""
        def check_status():
            try:
                response = requests.get(f"{self.api_url}/health", timeout=3)
                if response.status_code == 200:
                    data = response.json()
                    self.model_loaded = data.get('model_loaded', False)
                    
                    # Update UI in main thread
                    self.root.after(0, self.update_status_ui, True, data)
                else:
                    self.root.after(0, self.update_status_ui, False, {})
            except:
                self.root.after(0, self.update_status_ui, False, {})
        
        threading.Thread(target=check_status, daemon=True).start()
    
    def update_status_ui(self, connected, data):
        """Update status UI elements - only show positive status"""
        if connected and self.model_loaded:
            # Only show status when both API is connected AND model is loaded
            self.status_indicator.config(fg='#2ecc71')  # Green
            self.status_label.config(text="✅ API Connected & Ready")
            self.predict_btn.config(state='normal', bg='#27ae60')
            self.batch_predict_btn.config(state='normal', bg='#27ae60')
            self.footer_label.config(text="✅ API connected and ready for predictions!")
        elif connected:
            # API connected but model not loaded - show neutral status
            self.status_indicator.config(fg='#f39c12')  # Orange
            self.status_label.config(text="API Connected")
            self.predict_btn.config(state='normal', bg='#3498db')
            self.batch_predict_btn.config(state='normal', bg='#3498db')
            self.footer_label.config(text="⚠️  API connected - using fallback predictions")
        else:
            # API not connected - show minimal status
            self.status_indicator.config(fg='#e74c3c')  # Red
            self.status_label.config(text="Connecting...")
            self.predict_btn.config(state='disabled', bg='#95a5a6')
            self.batch_predict_btn.config(state='disabled', bg='#95a5a6')
            self.footer_label.config(text="🔌 Connect to API server at http://localhost:8000")
    
    def predict_sales(self):
        """Predict sales using the API"""
        threading.Thread(target=self._predict_sales_thread, daemon=True).start()
    
    def _predict_sales_thread(self):
        """Background thread for prediction"""
        try:
            self.root.after(0, lambda: self.footer_label.config(text="Making prediction..."))
            self.root.after(0, lambda: self.predict_btn.config(state='disabled', text="Predicting..."))
            
            # Prepare data for API
            product_data = {
                "discounted_price": self.discounted_price_var.get(),
                "actual_price": self.actual_price_var.get(),
                "discount_percentage": self.discount_percentage_var.get() / 100,  # Convert to decimal
                "rating": self.rating_var.get(),
                "rating_count": self.rating_count_var.get(),
                "category": self.category_var.get(),
                "sub_category1": self.sub_category1_var.get(),
                "sub_category2": self.sub_category2_var.get()
            }
            
            # Validate inputs in main thread
            if not self.validate_inputs(product_data):
                return
            
            # Make API request
            response = requests.post(
                f"{self.api_url}/predict",
                json=product_data,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                self.root.after(0, lambda: self.display_results(product_data, result))
                self.root.after(0, lambda: self.footer_label.config(text="✅ Prediction completed successfully!"))
            else:
                error_msg = f"API Error: {response.status_code}"
                self.root.after(0, lambda: messagebox.showerror("Prediction Error", error_msg))
                self.root.after(0, lambda: self.footer_label.config(text="Prediction failed"))
                
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: messagebox.showerror("Connection Error", "Cannot connect to API server!"))
            self.root.after(0, lambda: self.footer_label.config(text="API connection failed"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Prediction failed: {str(e)}"))
            self.root.after(0, lambda: self.footer_label.config(text=f"Error: {str(e)}"))
        finally:
            self.root.after(0, lambda: self.predict_btn.config(state='normal', text="🎯 Predict Sales"))
    
    def predict_batch(self):
        """Handle batch prediction"""
        threading.Thread(target=self._predict_batch_thread, daemon=True).start()
    
    def _predict_batch_thread(self):
        """Background thread for batch prediction"""
        try:
            self.root.after(0, lambda: self.batch_predict_btn.config(state='disabled', text="Processing..."))
            self.root.after(0, lambda: self.footer_label.config(text="Processing batch prediction..."))
            
            # Get and validate JSON
            json_text = self.json_input.get(1.0, tk.END).strip()
            try:
                products = json.loads(json_text)
                if not isinstance(products, list):
                    raise ValueError("JSON should be a list of products")
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("JSON Error", f"Invalid JSON format: {str(e)}"))
                return
            
            # Make batch API request
            response = requests.post(
                f"{self.api_url}/predict/batch",
                json={"products": products},
                timeout=30
            )
            
            if response.status_code == 200:
                results = response.json()
                self.root.after(0, lambda: self.display_batch_results(results))
                self.root.after(0, lambda: self.footer_label.config(text=f"✅ Batch prediction completed! {len(products)} products processed"))
            else:
                self.root.after(0, lambda: messagebox.showerror("Batch Error", f"API Error: {response.status_code}"))
                
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Batch prediction failed: {str(e)}"))
        finally:
            self.root.after(0, lambda: self.batch_predict_btn.config(state='normal', text="🚀 Predict Batch"))
    
    def validate_inputs(self, data):
        """Validate user inputs"""
        try:
            # Check prices
            if data['discounted_price'] <= 0:
                messagebox.showerror("Validation Error", "Discounted price must be greater than 0")
                return False
            
            if data['actual_price'] <= 0:
                messagebox.showerror("Validation Error", "Actual price must be greater than 0")
                return False
            
            if data['discounted_price'] > data['actual_price']:
                messagebox.showerror("Validation Error", "Discounted price cannot be greater than actual price")
                return False
            
            # Check rating
            if not (1 <= data['rating'] <= 5):
                messagebox.showerror("Validation Error", "Rating must be between 1 and 5")
                return False
            
            # Check discount percentage (already converted to decimal)
            if not (0 <= data['discount_percentage'] <= 1):
                messagebox.showerror("Validation Error", "Discount percentage must be between 0% and 100%")
                return False
            
            # Check rating count
            if data['rating_count'] < 0:
                messagebox.showerror("Validation Error", "Rating count cannot be negative")
                return False
            
            # Check category fields
            if not data['category'] or not data['sub_category1'] or not data['sub_category2']:
                messagebox.showerror("Validation Error", "Please select category, sub-category 1, and sub-category 2")
                return False
            
            return True
            
        except ValueError:
            messagebox.showerror("Validation Error", "Please enter valid numbers for all fields")
            return False
    
    def display_results(self, input_data, result):
        """Display prediction results"""
        self.results_text.config(state='normal')
        self.results_text.delete(1.0, tk.END)
        
        # Format results with enhanced styling
        predicted_units = result.get('predicted_units_sold', 0)
        status = result.get('status', 'unknown')
        
        results_text = f"""
╔══════════════════════════════════════════════════╗
║              SALES PREDICTION RESULTS            ║
╚══════════════════════════════════════════════════╝

📦 PRODUCT INFORMATION:
   ├─ Category: {input_data['category']}
   ├─ Sub-categories: {input_data['sub_category1']} / {input_data['sub_category2']}
   ├─ Price: ${input_data['discounted_price']:.2f} (was ${input_data['actual_price']:.2f})
   ├─ Discount: {input_data['discount_percentage']*100:.1f}%
   ├─ Rating: {input_data['rating']:.1f}/5 ⭐
   └─ Reviews: {input_data['rating_count']:,}

🎯 PREDICTION ANALYSIS:
   ├─ Predicted Units Sold: {predicted_units:,.0f}
   ├─ Prediction Method: {status.replace('_', ' ').title()}
   └─ Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

💡 BUSINESS INSIGHTS:
"""
        
        # Enhanced recommendations with realistic thresholds
        if predicted_units > 5000:
            results_text += "   ├─ 🚨 UNREALISTIC PREDICTION - Model may need recalibration\n   ├─ ⚠️  Verify input data quality\n   ├─ 🔧 Check model performance\n   └─ 📊 Review training data"
        elif predicted_units > 1000:
            results_text += "   ├─ 🚀 HIGH DEMAND - Excellent sales potential\n   ├─ 💰 Optimal pricing strategy\n   ├─ 📦 Consider increasing inventory\n   └─ ⭐ Strong market positioning"
        elif predicted_units > 500:
            results_text += "   ├─ 👍 SOLID PERFORMANCE - Good market reception\n   ├─ 📈 Potential for growth with marketing\n   ├─ 🔍 Monitor competitor pricing\n   └─ 💡 Consider seasonal promotions"
        elif predicted_units > 100:
            results_text += "   ├─ ⚠️  MODERATE DEMAND - Review strategy needed\n   ├─ 🎯 Consider targeted promotions\n   ├─ 📢 Boost marketing efforts\n   └─ 💰 Evaluate pricing competitiveness"
        else:
            results_text += "   ├─ 🔴 LOW DEMAND - Strategic review required\n   ├─ 💡 Consider bundle offers\n   ├─ 🏷️  Promotional campaigns needed\n   └─ 📊 Analyze market competition"
        
        # Only show model status if it's using fallback (don't show when model is loaded)
        if status != 'model_prediction':
            results_text += f"\n\n🔍 NOTE: Using business logic calculation"
        
        self.results_text.insert(1.0, results_text)
        self.results_text.config(state='disabled')
    
    def display_batch_results(self, results):
        """Display batch prediction results"""
        self.batch_results.config(state='normal')
        self.batch_results.delete(1.0, tk.END)
        
        total_products = results.get('total_products', 0)
        successful = results.get('successful_predictions', 0)
        batch_id = results.get('batch_id', 'N/A')
        
        summary = f"""
╔══════════════════════════════════════════════════╗
║               BATCH PREDICTION SUMMARY           ║
╚══════════════════════════════════════════════════╝

📊 SUMMARY:
   • Batch ID: {batch_id}
   • Total Products: {total_products}
   • Successful Predictions: {successful}
   • Failed Predictions: {total_products - successful}
   • Completion Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📈 INDIVIDUAL RESULTS:
"""
        
        for i, item in enumerate(results.get('predictions', [])):
            if 'prediction' in item:
                pred = item['prediction']
                summary += f"\n{i+1}. Product {item['product_index'] + 1}:\n"
                summary += f"   • Units: {pred.get('predicted_units_sold', 'N/A')}\n"
                summary += f"   • Method: {pred.get('status', 'N/A')}\n"
            else:
                summary += f"\n{i+1}. ❌ Error: {item.get('error', 'Unknown error')}"
        
        self.batch_results.insert(1.0, summary)
        self.batch_results.config(state='disabled')
    
    def validate_json(self):
        """Validate JSON input"""
        try:
            json_text = self.json_input.get(1.0, tk.END).strip()
            products = json.loads(json_text)
            
            if not isinstance(products, list):
                raise ValueError("JSON should be a list of products")
            
            # Validate each product has required fields
            required_fields = ['discounted_price', 'actual_price', 'discount_percentage', 'rating', 'rating_count', 'category', 'sub_category1', 'sub_category2']
            for i, product in enumerate(products):
                for field in required_fields:
                    if field not in product:
                        raise ValueError(f"Product {i+1} missing field: {field}")
            
            messagebox.showinfo("JSON Validation", f"✅ JSON is valid!\n\nFound {len(products)} products with correct structure.")
            
        except Exception as e:
            messagebox.showerror("JSON Validation", f"❌ Invalid JSON:\n\n{str(e)}")
    
    def clear_fields(self):
        """Clear all input fields"""
        self.discounted_price_var.set(45.99)
        self.actual_price_var.set(79.99)
        self.discount_percentage_var.set(42.5)  # Percentage
        self.rating_var.set(4.3)
        self.rating_count_var.set(1200)
        self.category_var.set("Electronics")
        self.sub_category1_var.set("Computers&Accessories")
        self.sub_category2_var.set("Accessories&Peripherals")
        
        self.results_text.config(state='normal')
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(1.0, "Fields cleared - ready for new prediction!")
        self.results_text.config(state='disabled')
        
        self.footer_label.config(text="Fields cleared - ready for new prediction")
    
    def clear_batch(self):
        """Clear batch input"""
        self.json_input.delete(1.0, tk.END)
        self.batch_results.config(state='normal')
        self.batch_results.delete(1.0, tk.END)
        self.batch_results.config(state='disabled')
        self.footer_label.config(text="Batch input cleared")

def main():
    # Check if requests is installed
    try:
        import requests
    except ImportError:
        print("Installing required packages...")
        import subprocess
        import sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
        import requests
    
    # Create and run GUI
    root = tk.Tk()
    app = SalesPredictorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
