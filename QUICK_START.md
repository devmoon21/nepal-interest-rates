# 🚀 Quick Start Guide - Nepal Interest Rates Web App

## Get Started in 3 Steps!

### Step 1: Navigate to Project Directory
```bash
cd nepal_interest_rates
```

### Step 2: Run the Application
```bash
./run.sh
```
*Or on Windows:*
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Step 3: Open Your Browser
Go to: **http://localhost:5000**

---

## 📖 What You'll See

### Home Page
- Overview of the application
- Navigation buttons for different bank types
- Information about data sources

### Dashboard
1. **Top Navigation**: Choose bank type (Commercial, Development, Finance, etc.)
2. **Tabs**: Switch between Deposit Products and Loan Products
3. **Table**: Editable interest rate fields for each bank/product combination

---

## ✏️ How to Update Interest Rates

1. **Click** on any rate field in the table
2. **Type** the new interest rate (e.g., 9.50)
3. **Press Enter** or click outside the field
4. **See** the green success notification
5. **Done!** The rate is saved to the database

---

## 📊 Sample Operations

### View All Commercial Banks
1. Click "Commercial Banks (20)" in navigation
2. See all commercial banks listed
3. View their deposit and loan rates

### Update a Rate
1. Find "Nabil Bank" row
2. Find "Fixed Deposit - 1 Year" column
3. Click the field and enter: 9.75
4. Press Enter
5. Rate is saved!

### Switch Product Types
1. Click "Deposit Products" tab to see deposits
2. Click "Loan Products" tab to see loans
3. Edit any rate in either tab

---

## 🔧 Advanced Features

### Import Data from CSV
```bash
python scraper.py --import-csv sample_import.csv
```

### Export Current Data
```bash
python scraper.py --export-csv my_rates.csv
```

### View Statistics
```bash
python scraper.py --stats
```

---

## 🎯 Key Features

✅ **Instant Updates**: Changes save automatically  
✅ **No Login Required**: Start using immediately  
✅ **Mobile Friendly**: Works on phones and tablets  
✅ **Visual Feedback**: Green notifications confirm saves  
✅ **Data Validation**: Only valid rates (0-100%) accepted  

---

## 🆘 Troubleshooting

### Port Already in Use
Edit `app.py` and change:
```python
app.run(debug=True, port=5001)  # Changed from 5000
```

### Database Not Found
The database is auto-created on first run. Just refresh the page.

### Changes Not Saving
- Check that Flask server is running
- Open browser console (F12) to check for errors
- Ensure you're entering valid numbers

---

## 📱 Navigation Tips

- **Click bank type buttons** at the top to filter
- **Use tabs** to switch between deposits and loans
- **Scroll horizontally** if table is too wide
- **Press Tab key** to move between rate fields quickly

---

## 🎨 What Makes This Special

1. **Direct Editing**: No forms, no submit buttons - just click and type
2. **Real-time**: See your changes instantly
3. **Comprehensive**: All major banks and products included
4. **Simple**: Intuitive interface, no training needed
5. **Powerful**: Full database behind the scenes

---

## 📂 File Structure

```
nepal_interest_rates/
├── app.py              ← Main application
├── templates/          ← HTML pages
├── static/             ← CSS and JavaScript
├── database/           ← SQLite database
└── scraper.py          ← Data import tools
```

---

## 🌟 Pro Tips

1. **Keyboard Navigation**: Press Tab to move between fields
2. **Decimal Places**: Enter rates with decimals (e.g., 9.50)
3. **Empty Fields**: Leave blank if rate not available
4. **Best Rates**: Automatically highlighted in green
5. **Compare**: Switch tabs to compare deposit vs loan rates

---

## 📞 Need Help?

1. Read the full **README.md** for detailed documentation
2. Check **PROJECT_SUMMARY.md** for technical details
3. Review sample data in **sample_import.csv**
4. Look at database schema in documentation

---

## ✅ You're Ready!

The application is fully functional with sample data.  
Start exploring and updating interest rates now!

**Enjoy using Nepal Interest Rates Comparison Dashboard! 🏦**
