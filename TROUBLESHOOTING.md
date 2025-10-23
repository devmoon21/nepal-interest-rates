# 🔧 TROUBLESHOOTING GUIDE

## ❌ Problem: "ModuleNotFoundError: No module named 'bs4'"

### ✅ Solution:

You need to use the virtual environment, not system Python.

### **Option 1: Use the Startup Script (RECOMMENDED)**

```bash
cd /Users/bikashadhikari/nepal_interest_rates
./start.sh
```

### **Option 2: Manual Activation**

```bash
cd /Users/bikashadhikari/nepal_interest_rates
source venv/bin/activate
python app.py
```

### **Option 3: Install Dependencies System-Wide (NOT RECOMMENDED)**

```bash
pip3 install Flask requests beautifulsoup4 lxml schedule
python3 app.py
```

---

## ❌ Problem: Virtual Environment Not Working

### ✅ Solution: Recreate Virtual Environment

```bash
cd /Users/bikashadhikari/nepal_interest_rates
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

---

## ❌ Problem: Port 5000 Already in Use

### ✅ Solution 1: Kill Existing Process

```bash
lsof -ti:5000 | xargs kill -9
```

### ✅ Solution 2: Change Port

Edit `app.py` and change the last line:

```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Changed to 5001
```

Then access at: http://localhost:5001

---

## ❌ Problem: Database Not Created

### ✅ Solution:

The database creates automatically on first run. Just make sure the `database` folder exists:

```bash
mkdir -p database
python app.py
```

---

## ❌ Problem: No Data in Dashboard

### ✅ Solution: Populate Sample Data

```bash
source venv/bin/activate
python populate_sample_data.py
```

This will add 234 interest rates to the database.

---

## ❌ Problem: "Permission Denied" When Running Scripts

### ✅ Solution: Make Scripts Executable

```bash
chmod +x start.sh
chmod +x run.sh
```

---

## ❌ Problem: Scraping Not Working

### ✅ Check:

1. **Internet Connection**: Make sure you're online
2. **Website Structure**: The scraper templates need customization for actual websites
3. **Run Manual Scraper**:

```bash
source venv/bin/activate
python advanced_scraper.py
```

---

## ❌ Problem: Application Crashes

### ✅ Check Logs:

```bash
tail -f app.log
```

Common issues:
- Database locked: Close any SQLite connections
- Missing dependencies: Reinstall requirements
- Port conflict: Change port or kill existing process

---

## ❌ Problem: Can't Edit Rates

### ✅ Solutions:

1. **Check JavaScript Console**: Press F12 in browser
2. **Verify AJAX Endpoint**: Make sure `/update_rate` route works
3. **Test Manually**:

```bash
curl -X POST http://localhost:5000/update_rate \
  -d "bank_id=1&product_id=1&rate=9.5"
```

---

## ❌ Problem: Tabs Not Switching

### ✅ Solutions:

1. **Clear Browser Cache**: Ctrl+Shift+R (or Cmd+Shift+R on Mac)
2. **Check JavaScript Errors**: F12 → Console tab
3. **Verify Static Files Loading**: Check network tab in DevTools

---

## ✅ QUICK COMMANDS REFERENCE

### Start Application (Recommended):
```bash
cd /Users/bikashadhikari/nepal_interest_rates
./start.sh
```

### Start Application (Manual):
```bash
cd /Users/bikashadhikari/nepal_interest_rates
source venv/bin/activate
python app.py
```

### Stop Application:
```bash
# Press Ctrl+C if running in foreground
# OR kill the process:
ps aux | grep "python app.py" | grep -v grep | awk '{print $2}' | xargs kill
```

### Check Database:
```bash
sqlite3 database/nepal_interest.db "SELECT COUNT(*) FROM interest_rates;"
```

### Reinstall Everything:
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python populate_sample_data.py
python app.py
```

---

## 📞 STILL HAVING ISSUES?

### Diagnostic Commands:

```bash
# Check Python version
python --version
python3 --version

# Check if virtual environment is active
which python
# Should show: /Users/bikashadhikari/nepal_interest_rates/venv/bin/python

# Check installed packages
pip list

# Check if port is free
lsof -i :5000

# Check database exists
ls -la database/

# Check file permissions
ls -la *.sh
```

---

## 🎯 CORRECT STARTUP PROCEDURE

**Always follow these steps:**

1. **Navigate to project directory:**
   ```bash
   cd /Users/bikashadhikari/nepal_interest_rates
   ```

2. **Use the startup script:**
   ```bash
   ./start.sh
   ```

3. **Open browser:**
   ```
   http://localhost:5000
   ```

**DO NOT:**
- ❌ Run with `/usr/local/bin/python3` directly
- ❌ Run with system Python
- ❌ Run without activating virtual environment

**ALWAYS:**
- ✅ Use `./start.sh`
- ✅ OR use `source venv/bin/activate` first
- ✅ Make sure you see `(venv)` in your terminal prompt

---

## 🔍 HOW TO VERIFY EVERYTHING IS WORKING

```bash
# 1. Check virtual environment
source venv/bin/activate
which python
# Should show path with "venv" in it

# 2. Check dependencies
pip list | grep -E "Flask|requests|beautifulsoup4|schedule"
# Should show all packages

# 3. Check database
ls -la database/nepal_interest.db
# Should exist

# 4. Check ports
lsof -i :5000
# Should be empty (port available)

# 5. Start app
python app.py
# Should start without errors
```

---

## 💡 TIPS FOR SUCCESS

1. **Always Use Virtual Environment**: It keeps dependencies isolated
2. **Use Startup Scripts**: They handle activation automatically
3. **Check Logs**: Look at `app.log` for errors
4. **Browser DevTools**: Press F12 to debug JavaScript issues
5. **Clear Cache**: When CSS/JS doesn't update, clear browser cache

---

## ✅ EVERYTHING WORKING?

If you see this message when starting:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

**You're good to go!** Open http://localhost:5000

---

**Created: 2024**  
**Project: Nepal Interest Rates Web App**  
**Version: 2.0**
