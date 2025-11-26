# Step-by-Step Setup Instructions for VENOM-3.o

## Prerequisites

Before starting, ensure you have the following installed:

- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **Node.js 16 or higher** - [Download Node.js](https://nodejs.org/)
- **npm** (comes with Node.js) or **yarn**
- **Git** (optional, for version control)

## Step 1: Verify Installation

### ⚠️ Windows Users: PowerShell Execution Policy

If you're using PowerShell on Windows and get an error when running `npm --version`, you need to fix the execution policy first. See **WINDOWS_SETUP.md** for detailed solutions.

**Quick fix (PowerShell as Administrator):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Alternative:** Use Command Prompt (CMD) instead of PowerShell - no admin rights needed.

### Check Python Version
```bash
python --version
# or
python3 --version
```
Should show Python 3.8 or higher.

### Check Node.js Version
```bash
node --version
```
Should show Node.js 16 or higher.

### Check npm Version
```bash
npm --version
```
Should show npm 8 or higher.

## Step 2: Navigate to Project Directory

```bash
cd Snake
# or wherever you extracted the project
```

## Step 3: Install Python Dependencies

### On Windows:
```bash
python -m pip install -r requirements.txt
```

### On Mac/Linux:
```bash
python3 -m pip install -r requirements.txt
```

**What this does:**
- Installs Flask (web framework)
- Installs Flask-CORS (for API cross-origin requests)
- Installs Werkzeug (WSGI utility library)

**Expected output:**
```
Successfully installed Flask-3.0.0 flask-cors-4.0.0 Werkzeug-3.0.1
```

## Step 4: Install Node.js Dependencies

```bash
npm install
```

**What this does:**
- Installs React and React DOM
- Installs Vite (build tool)
- Installs Tailwind CSS
- Installs PostCSS and Autoprefixer

**Expected output:**
```
added 123 packages, and audited 124 packages in 30s
```

**Note:** This may take 1-3 minutes depending on your internet connection.

## Step 5: Build the Frontend

```bash
npm run build
```

**What this does:**
- Compiles React components
- Processes Tailwind CSS
- Optimizes assets
- Creates production-ready files in `frontend/build/`

**Expected output:**
```
vite v5.0.x building for production...
✓ built in 2.34s
```

## Step 6: Verify Project Structure

Your project should now look like this:

```
Snake/
├── app.py
├── requirements.txt
├── package.json
├── models/
│   ├── __init__.py
│   └── database.py
├── routes/
│   ├── __init__.py
│   ├── classify.py
│   └── snakes.py
├── src/
│   ├── main.jsx
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── components/
│       ├── Header.jsx
│       ├── Footer.jsx
│       └── SnakeClassifier.jsx
└── frontend/
    └── build/          (generated after build)
```

## Step 7: Run the Application

### Start the Flask Server

```bash
python app.py
```

**What this does:**
- Initializes the SQLite database
- Starts the Flask web server
- Makes the app available at `http://localhost:5000`

**Expected output:**
```
✓ Database initialized with sample snake data
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

## Step 8: Access the Application

Open your web browser and navigate to:

```
http://localhost:5000
```

You should see the VENOM-3.o interface with:
- Dark mode theme
- "Upload Snake Image" section
- Modern UI design

## Step 9: Test the Application

### Test Image Upload:
1. Click on the upload area
2. Select any image file (JPG, PNG, JPEG)
3. Click "Classify Snake"
4. View the classification results

**Note:** Currently using mock classification (random selection from database). To use real ML model, see ML Integration section in README.md.

## Development Mode (Optional)

For development with hot reloading:

### Terminal 1 - Backend:
```bash
python app.py
```

### Terminal 2 - Frontend:
```bash
npm run dev
```

Then access the app at `http://localhost:5173` (Vite dev server)

## Troubleshooting

### Issue: "python: command not found"
**Solution:**
- Use `python3` instead of `python`
- Or install Python and add it to PATH

### Issue: "npm: command not found"
**Solution:**
- Install Node.js from nodejs.org
- Restart your terminal after installation

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Issue: Port 5000 already in use
**Solution:**
```bash
# Windows
set PORT=5001
python app.py

# Mac/Linux
export PORT=5001
python app.py
```

### Issue: Frontend not loading
**Solution:**
1. Make sure you ran `npm run build`
2. Check that `frontend/build/` directory exists
3. Verify `index.html` exists in `frontend/build/`

### Issue: Database errors
**Solution:**
1. Delete `venom_snakes.db` file
2. Restart the application
3. Database will be recreated automatically

### Issue: CORS errors in browser
**Solution:**
- Flask-CORS should handle this automatically
- If issues persist, check that flask-cors is installed:
  ```bash
  pip install flask-cors
  ```

## Next Steps

1. **Test API endpoints** using curl or Postman
2. **Add more snake species** to the database (edit `models/database.py`)
3. **Integrate ML model** (see README.md for instructions)
4. **Customize UI** (edit `tailwind.config.js` and component files)
5. **Deploy to production** (Heroku, AWS, etc.)

## Quick Commands Reference

```bash
# Install dependencies
pip install -r requirements.txt
npm install

# Build frontend
npm run build

# Run application
python app.py

# Development mode (two terminals)
python app.py        # Terminal 1
npm run dev          # Terminal 2

# Check Python version
python --version

# Check Node.js version
node --version
```

## Success Indicators

✅ All packages installed without errors  
✅ `npm run build` completes successfully  
✅ `frontend/build/` directory is created  
✅ `python app.py` starts without errors  
✅ Database file `venom_snakes.db` is created  
✅ App opens in browser at `http://localhost:5000`  
✅ Upload interface is visible  
✅ Can upload and classify images  

## Need Help?

1. Check the `README.md` for detailed documentation
2. Review error messages in the terminal
3. Verify all prerequisites are installed
4. Check that ports 5000 and 5173 are not in use

---

**Congratulations!** Your VENOM-3.o application is now set up and ready to use! 🐍

