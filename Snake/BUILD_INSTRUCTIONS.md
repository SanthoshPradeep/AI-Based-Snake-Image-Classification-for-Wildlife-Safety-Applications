# Quick Build Instructions

You're seeing this because the frontend needs to be built. Follow these steps:

## Step 1: Choose Your Terminal

### Option A: Use Command Prompt (CMD) - Recommended ✅
**No admin rights needed!**

1. Press `Win + R`
2. Type `cmd` and press Enter
3. Navigate to project:
   ```cmd
   cd C:\Users\DELL\Desktop\Snake
   ```

### Option B: Fix PowerShell First
If you want to use PowerShell, fix execution policy first (see WINDOWS_SETUP.md)

---

## Step 2: Build the Frontend

### Method 1: Use the Build Script (Easiest)
Just double-click `build.bat` in your project folder!

Or run it from CMD:
```cmd
build.bat
```

### Method 2: Manual Build

In your terminal (CMD or fixed PowerShell):

```cmd
npm install
```

Wait for it to complete (1-3 minutes). You should see:
```
added XXX packages, and audited XXX packages in XXs
```

Then run:
```cmd
npm run build
```

Wait for it to complete. You should see:
```
✓ built in X.XXs
```

---

## Step 3: Verify Build

Check that the build folder was created:
```cmd
dir frontend\build
```

You should see `index.html` and other files in that folder.

---

## Step 4: Start the App

Make sure Flask is running:
```cmd
python app.py
```

You should see:
```
✓ Database initialized with sample snake data
 * Running on http://0.0.0.0:5000
```

---

## Step 5: Open in Browser

Open your browser and go to:
```
http://localhost:5000
```

You should now see the VENOM-3.o interface! 🎉

---

## Troubleshooting

### "npm is not recognized"
- Node.js is not installed or not in PATH
- Download from [nodejs.org](https://nodejs.org/)
- Restart terminal after installation

### PowerShell execution policy error
- Use Command Prompt (CMD) instead
- Or see WINDOWS_SETUP.md for PowerShell fix

### Build fails with errors
- Check Node.js version: `node --version` (should be 16+)
- Delete `node_modules` folder and `package-lock.json`
- Run `npm install` again

### Still seeing "Frontend Not Built"
- Make sure `npm run build` completed successfully
- Check that `frontend/build/index.html` exists
- Restart Flask (`python app.py`)

---

## Quick Commands Reference

```cmd
cd C:\Users\DELL\Desktop\Snake
npm install
npm run build
python app.py
```

Then open: http://localhost:5000

---

**That's it! Your app should be working now.** 🐍

