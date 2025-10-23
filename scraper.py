"""
Data scraper for Nepal Interest Rates
This script can be used to automate data collection from various sources
"""

import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime
import json

class InterestRateScraper:
    def __init__(self, db_path='database/nepal_interest.db'):
        self.db_path = db_path
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
    
    def get_db_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def scrape_financial_notices(self):
        """
        Scrape interest rates from financialnotices.com
        Note: This is a template - actual implementation depends on website structure
        """
        try:
            url = 'https://www.financialnotices.com'
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # TODO: Implement actual scraping logic based on website structure
            # This is a placeholder showing the approach
            
            print(f"Successfully fetched data from {url}")
            print("Note: Implement specific scraping logic based on website structure")
            
            return []
            
        except requests.RequestException as e:
            print(f"Error fetching data: {e}")
            return []
    
    def scrape_nrb_data(self):
        """
        Scrape data from Nepal Rastra Bank website
        Note: This is a template - actual implementation depends on website structure
        """
        try:
            url = 'https://www.nrb.org.np'
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # TODO: Implement actual scraping logic
            
            print(f"Successfully fetched data from {url}")
            print("Note: Implement specific scraping logic based on website structure")
            
            return []
            
        except requests.RequestException as e:
            print(f"Error fetching data: {e}")
            return []
    
    def update_rates_in_db(self, rates_data):
        """
        Update interest rates in the database
        
        Args:
            rates_data: List of dictionaries with keys: bank_name, product_name, rate
        """
        conn = self.get_db_connection()
        cursor = conn.cursor()
        
        updated_count = 0
        
        for rate_info in rates_data:
            try:
                # Get bank_id
                cursor.execute('SELECT id FROM banks WHERE name = ?', (rate_info['bank_name'],))
                bank_row = cursor.fetchone()
                if not bank_row:
                    print(f"Bank not found: {rate_info['bank_name']}")
                    continue
                bank_id = bank_row['id']
                
                # Get product_id
                cursor.execute('SELECT id FROM products WHERE name = ?', (rate_info['product_name'],))
                product_row = cursor.fetchone()
                if not product_row:
                    print(f"Product not found: {rate_info['product_name']}")
                    continue
                product_id = product_row['id']
                
                # Update or insert rate
                cursor.execute('''
                    INSERT INTO interest_rates (bank_id, product_id, rate, effective_date, last_updated)
                    VALUES (?, ?, ?, date('now'), datetime('now'))
                    ON CONFLICT(bank_id, product_id) 
                    DO UPDATE SET rate = excluded.rate, last_updated = datetime('now')
                ''', (bank_id, product_id, rate_info['rate']))
                
                updated_count += 1
                
            except Exception as e:
                print(f"Error updating rate: {e}")
                continue
        
        conn.commit()
        conn.close()
        
        print(f"Updated {updated_count} interest rates")
        return updated_count
    
    def import_from_csv(self, csv_file_path):
        """
        Import interest rates from a CSV file
        
        CSV Format: bank_name, product_name, rate
        """
        import csv
        
        rates_data = []
        
        try:
            with open(csv_file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    rates_data.append({
                        'bank_name': row['bank_name'],
                        'product_name': row['product_name'],
                        'rate': float(row['rate'])
                    })
            
            print(f"Loaded {len(rates_data)} records from CSV")
            return self.update_rates_in_db(rates_data)
            
        except Exception as e:
            print(f"Error importing CSV: {e}")
            return 0
    
    def export_to_csv(self, output_file='interest_rates_export.csv'):
        """Export current interest rates to CSV"""
        import csv
        
        conn = self.get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                b.name as bank_name,
                b.bank_type,
                p.name as product_name,
                p.product_type,
                ir.rate,
                ir.effective_date,
                ir.last_updated
            FROM interest_rates ir
            JOIN banks b ON ir.bank_id = b.id
            JOIN products p ON ir.product_id = p.id
            ORDER BY b.name, p.name
        ''')
        
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            print("No data to export")
            return
        
        with open(output_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Bank Name', 'Bank Type', 'Product Name', 'Product Type', 
                           'Rate (%)', 'Effective Date', 'Last Updated'])
            
            for row in rows:
                writer.writerow([
                    row['bank_name'],
                    row['bank_type'],
                    row['product_name'],
                    row['product_type'],
                    row['rate'],
                    row['effective_date'],
                    row['last_updated']
                ])
        
        print(f"Exported {len(rows)} records to {output_file}")
    
    def get_rate_statistics(self):
        """Get statistical summary of interest rates"""
        conn = self.get_db_connection()
        cursor = conn.cursor()
        
        # Deposit rates statistics
        cursor.execute('''
            SELECT 
                p.name as product,
                MIN(ir.rate) as min_rate,
                MAX(ir.rate) as max_rate,
                AVG(ir.rate) as avg_rate,
                COUNT(*) as bank_count
            FROM interest_rates ir
            JOIN products p ON ir.product_id = p.id
            WHERE p.product_type = 'Deposit'
            GROUP BY p.name
        ''')
        
        deposit_stats = cursor.fetchall()
        
        # Loan rates statistics
        cursor.execute('''
            SELECT 
                p.name as product,
                MIN(ir.rate) as min_rate,
                MAX(ir.rate) as max_rate,
                AVG(ir.rate) as avg_rate,
                COUNT(*) as bank_count
            FROM interest_rates ir
            JOIN products p ON ir.product_id = p.id
            WHERE p.product_type = 'Loan'
            GROUP BY p.name
        ''')
        
        loan_stats = cursor.fetchall()
        conn.close()
        
        print("\n=== DEPOSIT RATES STATISTICS ===")
        print(f"{'Product':<30} {'Min %':<10} {'Max %':<10} {'Avg %':<10} {'Banks':<10}")
        print("-" * 70)
        for row in deposit_stats:
            print(f"{row['product']:<30} {row['min_rate']:<10.2f} {row['max_rate']:<10.2f} "
                  f"{row['avg_rate']:<10.2f} {row['bank_count']:<10}")
        
        print("\n=== LOAN RATES STATISTICS ===")
        print(f"{'Product':<30} {'Min %':<10} {'Max %':<10} {'Avg %':<10} {'Banks':<10}")
        print("-" * 70)
        for row in loan_stats:
            print(f"{row['product']:<30} {row['min_rate']:<10.2f} {row['max_rate']:<10.2f} "
                  f"{row['avg_rate']:<10.2f} {row['bank_count']:<10}")
        
        return {'deposits': deposit_stats, 'loans': loan_stats}


def main():
    """Main function for command-line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Nepal Interest Rates Data Scraper')
    parser.add_argument('--scrape-fn', action='store_true', 
                       help='Scrape data from Financial Notices')
    parser.add_argument('--scrape-nrb', action='store_true',
                       help='Scrape data from Nepal Rastra Bank')
    parser.add_argument('--import-csv', type=str,
                       help='Import data from CSV file')
    parser.add_argument('--export-csv', type=str, default='interest_rates_export.csv',
                       help='Export data to CSV file')
    parser.add_argument('--stats', action='store_true',
                       help='Show interest rate statistics')
    
    args = parser.parse_args()
    
    scraper = InterestRateScraper()
    
    if args.scrape_fn:
        print("Scraping Financial Notices...")
        data = scraper.scrape_financial_notices()
        if data:
            scraper.update_rates_in_db(data)
    
    if args.scrape_nrb:
        print("Scraping Nepal Rastra Bank...")
        data = scraper.scrape_nrb_data()
        if data:
            scraper.update_rates_in_db(data)
    
    if args.import_csv:
        print(f"Importing from {args.import_csv}...")
        scraper.import_from_csv(args.import_csv)
    
    if args.export_csv:
        print(f"Exporting to {args.export_csv}...")
        scraper.export_to_csv(args.export_csv)
    
    if args.stats:
        scraper.get_rate_statistics()
    
    if not any([args.scrape_fn, args.scrape_nrb, args.import_csv, 
                args.export_csv, args.stats]):
        parser.print_help()


if __name__ == '__main__':
    main()
