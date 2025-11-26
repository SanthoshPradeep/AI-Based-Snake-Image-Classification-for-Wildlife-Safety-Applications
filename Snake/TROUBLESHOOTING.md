# Troubleshooting Guide for VENOM-3.o

## Common Issues and Solutions

### 1. "Not Found" Error When Accessing the App

**Symptom:** You see "Not Found" or "The requested URL was not found on the server" when opening `http://localhost:5000`

**Cause:** The frontend hasn't been built yet - the `frontend/build` directory doesn't exist.

**Solution:**

#### Step 1: Fix PowerShell Execution Policy (if needed)
If you're getting npm errors in PowerShell, see **WINDOWS_SETUP.md** or use Command Prompt instead.

#### Step 2: Install Node Dependencies
```bash
npm install
```

#### Step 3: Build the Frontend
```bash
npm run build
```

#### Step 4: Verify Build
Check that `frontend/build/` directory exists with `index.html` inside.

#### Step 5: Restart Flask
Stop Flask (Ctrl+C) and restart:
```bash
python app.py
```

#### Step 6: Access the App
Open `http://localhost:5000` in your browser.

---

### 2. PowerShell Execution Policy Error

**Symptom:**
```
npm : File C:\Program Files\nodejs\npm.ps1 cannot be loaded because running 
scripts is disabled on this system.
```

**Solution:** See **WINDOWS_SETUP.md** for detailed solutions.

**Quick Fix (PowerShell as Admin):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Alternative:** Use Command Prompt (CMD) instead of PowerShell.

---

### 3. "ModuleNotFoundError: No module named 'flask'"

**Symptom:** Python can't find Flask or other dependencies.

**Solution:**
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Verify installation:**
```bash
python -c "import flask; print(flask.__version__)"
```

---

### 4. Port 5000 Already in Use

**Symptom:** Flask can't start because port 5000 is already in use.

**Solution A - Use a Different Port:**
```bash
# Windows PowerShell
$env:PORT=5001
python app.py

# Windows Command Prompt
set PORT=5001
python app.py

# Mac/Linux
export PORT=5001
python app.py
```

**Solution B - Find and Kill the Process:**
```bash
# Windows - Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

---

### 5. Frontend Build Fails

**Symptom:** `npm run build` shows errors.

**Solution:**

1. **Clear node_modules and rebuild:**
   ```bash
   # Delete node_modules
   rm -r node_modules    # Mac/Linux
   rmdir /s node_modules # Windows CMD
   
   # Delete package-lock.json
   del package-lock.json  # Windows
   rm package-lock.json   # Mac/Linux
   
   # Reinstall
   npm install
   npm run build
   ```

2. **Check Node.js version:**
   ```bash
   node --version
   ```
   Should be Node.js 16 or higher. If not, update Node.js from [nodejs.org](https://nodejs.org/)

3. **Check for error messages** in the build output and search for solutions online.

---

### 6. Database Errors

**Symptom:** Errors related to SQLite database.

**Solution:**

1. **Delete and recreate database:**
   ```bash
   # Delete the database file
   del venom_snakes.db  # Windows
   rm venom_snakes.db   # Mac/Linux
   ```

2. **Restart the app** - database will be recreated automatically.

---

### 7. CORS Errors in Browser

**Symptom:** Browser console shows CORS errors when making API requests.

**Solution:**

1. **Verify Flask-CORS is installed:**
   ```bash
   pip install flask-cors
   ```

2. **Check app.py** - CORS should be enabled:
   ```python
   from flask_cors import CORS
   CORS(app)
   ```

3. **If using development mode**, make sure both Flask (port 5000) and Vite (port 5173) are running.

---

### 8. Images Not Uploading

**Symptom:** Image upload button doesn't work or classification fails.

**Solution:**

1. **Check file size** - Maximum is 10MB
2. **Check file format** - Only JPG, PNG, JPEG are supported
3. **Check browser console** for JavaScript errors (F12 → Console)
4. **Check Flask console** for backend errors

---

### 9. Classification Returns Random Results

**Symptom:** Every classification returns a different random snake.

**This is expected!** The app currently uses mock classification. To use a real ML model:

1. See **README.md** section "Machine Learning Integration"
2. Train or obtain a snake classification model
3. Replace `mock_classify_snake()` function in `routes/classify.py`

---

### 10. App Shows "Frontend Not Built" Message

**Symptom:** Browser shows an HTML page saying "Frontend Not Built"

**Solution:** This is a helpful error message. Follow the instructions on the page:

```bash
npm install
npm run build
```

Then restart Flask.

---

### 11. "Cannot GET /" Error

**Symptom:** Browser shows "Cannot GET /" error

**Cause:** Flask app isn't running or frontend isn't built.

**Solution:**

1. **Check if Flask is running:**
   - Look for output: `* Running on http://0.0.0.0:5000`
   - If not, run `python app.py`

2. **Check if frontend is built:**
   ```bash
   # Check if directory exists
   dir frontend\build     # Windows CMD
   ls frontend/build      # Mac/Linux
   ```

3. **If missing, build it:**
   ```bash
   npm run build
   ```

---

### 12. Development Mode Not Working

**Symptom:** `npm run dev` doesn't work or frontend doesn't reload.

**Solution:**

1. **Check if Vite dev server starts:**
   - Should show: `Local: http://localhost:5173/`
   - If not, check for port conflicts

2. **Use the correct URL:**
   - Frontend (Vite): `http://localhost:5173`
   - Backend (Flask): `http://localhost:5000`

3. **Check both are running:**
   - Flask in one terminal
   - `npm run dev` in another terminal

---

## Quick Diagnostic Checklist

Run through this checklist to diagnose issues:

- [ ] Python 3.8+ installed? (`python --version`)
- [ ] Node.js 16+ installed? (`node --version`)
- [ ] npm working? (`npm --version`)
- [ ] Python dependencies installed? (`pip list | findstr Flask`)
- [ ] Node dependencies installed? (`dir node_modules` or `ls node_modules`)
- [ ] Frontend built? (`dir frontend\build` or `ls frontend/build`)
- [ ] Flask running? (Check terminal for "Running on...")
- [ ] Correct URL? (`http://localhost:5000`)
- [ ] Browser console clean? (F12 → Console, check for errors)
- [ ] Flask console clean? (Check terminal for errors)

---

## Still Having Issues?

1. **Check the error message** - Read it carefully
2. **Check the logs:**
   - Flask terminal output
   - Browser console (F12)
   - Browser network tab (F12 → Network)
3. **Review the setup:**
   - Follow **SETUP.md** step by step
   - Verify each step completes successfully
4. **Common fixes:**
   - Restart Flask
   - Clear browser cache
   - Rebuild frontend
   - Reinstall dependencies

---

## Getting Help

If you're still stuck:

1. Check the error message in detail
2. Check Flask terminal output
3. Check browser console (F12)
4. Verify your setup matches **SETUP.md**
5. Search for the specific error message online
6. Check that all prerequisites are installed correctly

---

**Remember:** Most issues are resolved by:
1. Building the frontend (`npm run build`)
2. Ensuring Flask is running (`python app.py`)
3. Using the correct URL (`http://localhost:5000`)

