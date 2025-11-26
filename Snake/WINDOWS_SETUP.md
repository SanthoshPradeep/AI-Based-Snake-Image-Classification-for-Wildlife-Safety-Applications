# Windows PowerShell Setup for VENOM-3.o

## Fixing PowerShell Execution Policy Issue

If you're getting this error:
```
npm : File C:\Program Files\nodejs\npm.ps1 cannot be loaded because running 
scripts is disabled on this system.
```

This is because PowerShell's execution policy is blocking scripts. Here are solutions:

## Solution 1: Change Execution Policy (Recommended)

### Option A: For Current User Only (Safest)
Open PowerShell as Administrator and run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then type `Y` when prompted.

### Option B: For Current Session Only (Temporary)
If you don't have admin rights, run this in your current PowerShell window:

```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
```

This only affects the current PowerShell session.

### Option C: Unblock npm Script Specifically
Run PowerShell as Administrator:

```powershell
Unblock-File -Path "C:\Program Files\nodejs\npm.ps1"
Unblock-File -Path "C:\Program Files\nodejs\npm.cmd"
```

## Solution 2: Use Command Prompt Instead

If you prefer not to change PowerShell settings, use **Command Prompt (CMD)** instead:

1. Press `Win + R`
2. Type `cmd` and press Enter
3. Navigate to your project:
   ```cmd
   cd C:\Users\DELL\Desktop\Snake
   ```
4. Run npm commands normally:
   ```cmd
   npm --version
   npm install
   npm run build
   ```

## Solution 3: Verify the Fix

After applying Solution 1, verify it works:

```powershell
npm --version
```

You should see the npm version number (e.g., `9.2.0`) instead of an error.

## Complete Windows Setup Steps

### Step 1: Fix PowerShell (if needed)
Choose one of the solutions above.

### Step 2: Install Python Dependencies
```powershell
python -m pip install -r requirements.txt
```

### Step 3: Install Node.js Dependencies
```powershell
npm install
```

### Step 4: Build Frontend
```powershell
npm run build
```

### Step 5: Run the App
```powershell
python app.py
```

## Alternative: Use Git Bash

If you have Git installed, you can also use **Git Bash** which doesn't have these restrictions:

1. Right-click in your project folder
2. Select "Git Bash Here"
3. Run commands normally:
   ```bash
   npm install
   npm run build
   python app.py
   ```

## Understanding Execution Policies

- **Restricted**: No scripts allowed (Windows default)
- **RemoteSigned**: Local scripts allowed, downloaded scripts need signature
- **Unrestricted**: All scripts allowed (not recommended)
- **Bypass**: No restrictions (use only for current session)

**Recommended**: Use `RemoteSigned` for CurrentUser scope - it's secure and allows npm to work.

## Troubleshooting

### If Solution 1 doesn't work:
1. Make sure you're running PowerShell as Administrator
2. Try Solution 2 (use Command Prompt instead)
3. Or use Git Bash (Solution Alternative)

### If npm still doesn't work:
1. Verify Node.js is installed: `node --version`
2. Reinstall Node.js from [nodejs.org](https://nodejs.org/)
3. Restart your terminal after installation

## Quick Reference

**PowerShell as Admin:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Command Prompt (no admin needed):**
```cmd
cd C:\Users\DELL\Desktop\Snake
npm install
npm run build
python app.py
```

---

**After fixing the execution policy, continue with the setup steps in SETUP.md**


