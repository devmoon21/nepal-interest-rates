# Nepal Interest Rates - Comparative Analysis Web App

A comprehensive web application for comparing interest rates across financial institutions in Nepal.

## Features

✅ **Dynamic Interactive Dashboard**
- Real-time comparison of interest rates
- Separate tabs for Deposit and Loan products
- Category-wise bank filtering (Commercial, Development, Finance, Microfinance, Infrastructure)

✅ **Editable Database Fields**
- Click any rate field to edit
- Auto-save functionality
- Visual feedback on updates

✅ **Comprehensive Coverage**
- Commercial Banks: 20
- Development Banks: 17
- Finance Companies: 17
- Microfinance: 52
- Infrastructure Development Bank: 1

✅ **Data Sources Integration**
- Financial Notices (https://www.financialnotices.com)
- Nepal Rastra Bank (https://www.nrb.org.np)
- Individual bank websites

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to project directory**
```bash
cd nepal_interest_rates
```

2. **Create virtual environment (recommended)**
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

5. **Access the web app**
Open your browser and go to: `http://localhost:5000`

## Usage Guide

### Viewing Interest Rates

1. **Home Page**: Select a bank type from the navigation menu
2. **Dashboard**: Switch between "Deposit Products" and "Loan Products" tabs
3. **Compare**: View rates across all banks in a tabular format

### Updating Interest Rates

1. Click on any rate input field
2. Enter the new interest rate (0-100)
3. Press Enter or click outside the field
4. The change is automatically saved to the database
5. You'll see a success notification

### Navigation

- Use the top navigation bar to filter by bank type
- Toggle between Deposit and Loan tabs
- Return to home page using the breadcrumb navigation

## Database Structure

The app uses SQLite database with three main tables:

### Banks Table
- id (Primary Key)
- name (Bank name)
- bank_type (Commercial, Development, Finance, Microfinance, Infrastructure)
- website (Bank website URL)
- contact (Contact number)
- last_updated (Last update date)

### Products Table
- id (Primary Key)
- name (Product name)
- product_type (Deposit/Loan)
- description (Product description)

### Interest Rates Table
- id (Primary Key)
- bank_id (Foreign Key to Banks)
- product_id (Foreign Key to Products)
- rate (Interest rate percentage)
- effective_date (Date when rate became effective)
- last_updated (Timestamp of last update)

## API Endpoints

The application provides REST API endpoints for programmatic access:

- `GET /api/banks` - Get all banks
- `GET /api/products` - Get all products
- `GET /api/rates` - Get all interest rates with bank and product details
- `POST /update_rate` - Update an interest rate

## Future Enhancements

🔜 **Planned Features**
- Automated data scraping from financialnotices.com
- Historical rate tracking and trends
- Email notifications for rate changes
- Export to CSV/Excel functionality
- Advanced filtering and sorting options
- Mobile app version
- User authentication for admin access
- Bulk upload via CSV

## Data Sources

- **Financial Notices**: https://www.financialnotices.com
  - Monthly interest rate updates
  
- **Nepal Rastra Bank**: https://www.nrb.org.np
  - Regulatory information and guidelines
  
- **BankByaj**: https://bankbyaj.com
  - Reference implementation

- **Individual Bank Websites**
  - Direct updates from bank websites

## Contributing

To add new banks or products:

1. Access the database directly or
2. Use the API endpoints to add entries
3. The dashboard will automatically reflect new entries

## Technical Stack

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Design**: Responsive, Mobile-first approach

## Troubleshooting

### Database not found
- Ensure the `database` folder exists in the project directory
- Run the app once to auto-create the database

### Port already in use
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

### Changes not saving
- Check browser console for JavaScript errors
- Ensure the Flask server is running
- Verify database file permissions

## License

This project is open source and available for educational and commercial use.

## Support

For issues, questions, or contributions, please contact the development team or create an issue in the project repository.

---

**Note**: This application is designed for comparative analysis purposes. Always verify interest rates with the respective financial institutions before making financial decisions.
