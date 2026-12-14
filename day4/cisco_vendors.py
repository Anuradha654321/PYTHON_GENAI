import os
from datetime import datetime

# Products with their costs
PRODUCTS = {
    'px': 100,
    'py': 500,
    'pz': 1500
}

class Vendor:
    """Class representing a vendor with products and pricing"""
    
    def __init__(self, vendor_name, products_dict):
        """
        Initialize vendor with name and products
        vendor_name: str - name of the vendor (v1, v2, v3)
        products_dict: dict - products and their costs
        """
        self.vendor_name = vendor_name
        self.products = products_dict
        self.log_file = f"vendor_{vendor_name}_log.txt"
        self.create_log_header()
    
    def create_log_header(self):
        """Create log file with header"""
        with open(self.log_file, 'w') as f:
            f.write(f"{'='*50}\n")
            f.write(f"Vendor: {self.vendor_name.upper()}\n")
            f.write(f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'='*50}\n\n")
    
    def log_products(self):
        """Log all products with their prices"""
        with open(self.log_file, 'a') as f:
            f.write(f"Products and Prices for {self.vendor_name}:\n")
            f.write(f"{'-'*40}\n")
            for product, price in self.products.items():
                f.write(f"  Product: {product.upper()} | Price: ${price}\n")
            f.write(f"{'-'*40}\n\n")
    
    def display_products(self):
        """Display products in console"""
        print(f"\n{'='*50}")
        print(f"Vendor: {self.vendor_name.upper()}")
        print(f"{'='*50}")
        for product, price in self.products.items():
            print(f"  {product.upper()}: ${price}")
        print(f"{'='*50}\n")
    
    def get_total_inventory_value(self):
        """Calculate total value of inventory"""
        return sum(self.products.values())


class CiscoCompany:
    """Class representing Cisco Company with multiple vendors"""
    
    def __init__(self, company_name):
        """
        Initialize Cisco Company
        company_name: str - name of the company
        """
        self.company_name = company_name
        self.vendors = []
        self.master_log = "cisco_master_log.txt"
        self.create_master_log_header()
    
    def create_master_log_header(self):
        """Create master log file"""
        with open(self.master_log, 'w') as f:
            f.write(f"{'='*60}\n")
            f.write(f"CISCO COMPANY - VENDOR PRODUCTS LOG\n")
            f.write(f"Company: {self.company_name}\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'='*60}\n\n")
    
    def add_vendor(self, vendor):
        """Add a vendor to the company"""
        self.vendors.append(vendor)
        self.append_to_master_log(vendor)
    
    def append_to_master_log(self, vendor):
        """Append vendor information to master log"""
        with open(self.master_log, 'a') as f:
            f.write(f"Vendor: {vendor.vendor_name.upper()}\n")
            f.write(f"{'-'*40}\n")
            for product, price in vendor.products.items():
                f.write(f"  {product}: ${price}\n")
            total = vendor.get_total_inventory_value()
            f.write(f"  Total Inventory Value: ${total}\n")
            f.write(f"{'-'*40}\n\n")
    
    def display_all_vendors(self):
        """Display all vendors and products"""
        print(f"\n{'*'*60}")
        print(f"{self.company_name} - ALL VENDORS")
        print(f"{'*'*60}")
        for vendor in self.vendors:
            vendor.display_products()
    
    def generate_vendor_logs(self):
        """Generate individual log files for each vendor"""
        for vendor in self.vendors:
            vendor.log_products()
        print(f"\n[SUCCESS] Vendor log files created:")
        for vendor in self.vendors:
            print(f"  - {vendor.log_file}")
    
    def generate_summary_report(self):
        """Generate summary report"""
        print(f"\n{'='*60}")
        print(f"SUMMARY REPORT - {self.company_name}")
        print(f"{'='*60}")
        
        total_company_value = 0
        for vendor in self.vendors:
            vendor_total = vendor.get_total_inventory_value()
            total_company_value += vendor_total
            print(f"  {vendor.vendor_name.upper()}: ${vendor_total}")
        
        print(f"{'='*60}")
        print(f"  TOTAL COMPANY INVENTORY VALUE: ${total_company_value}")
        print(f"{'='*60}\n")
        
        # Append to master log
        with open(self.master_log, 'a') as f:
            f.write(f"\nSUMMARY REPORT\n")
            f.write(f"{'='*40}\n")
            for vendor in self.vendors:
                vendor_total = vendor.get_total_inventory_value()
                f.write(f"{vendor.vendor_name.upper()}: ${vendor_total}\n")
            f.write(f"TOTAL COMPANY VALUE: ${total_company_value}\n")
            f.write(f"{'='*40}\n")


# MAIN EXECUTION
if __name__ == "__main__":
    # Create Cisco Company
    cisco = CiscoCompany("CISCO Systems")
    
    # Create vendors with products
    vendor_v1 = Vendor("v1", PRODUCTS.copy())
    vendor_v2 = Vendor("v2", PRODUCTS.copy())
    vendor_v3 = Vendor("v3", PRODUCTS.copy())
    
    # Add vendors to company
    cisco.add_vendor(vendor_v1)
    cisco.add_vendor(vendor_v2)
    cisco.add_vendor(vendor_v3)
    
    # Display all vendors
    cisco.display_all_vendors()
    
    # Generate individual vendor logs
    cisco.generate_vendor_logs()
    
    # Generate summary report
    cisco.generate_summary_report()
    
    # Display log files created
    print(f"\nLog Files Created:")
    print(f"  1. {cisco.master_log} (Master log)")
    for vendor in cisco.vendors:
        print(f"  2. {vendor.log_file}")
