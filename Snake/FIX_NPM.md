# Fixing npm Corruption Issue

## Problem
You're getting: `Error: Cannot find module '../../package.json'`

This means npm itself is corrupted or has installation issues.

## Solutions (Try in Order)

### Solution 1: Reinstall npm via Node.js (Recommended)

npm comes with Node.js, so reinstalling Node.js will fix npm.

1. **Download Node.js installer:**
   - Go to [nodejs.org](https://nodejs.org/)
   - Download the LTS version (currently v20.x or v22.x)
   - **Important:** Choose the same version or newer

2. **Run the installer:**
   - Run the downloaded `.msi` file
   - Check "Automatically install necessary tools" if prompted
   - Complete the installation

3. **Restart your terminal/computer:**
   - Close all terminal windows
   - Reopen Command Prompt or PowerShell

4. **Verify it works:**
   ```cmd
   node --version
   npm --version
   ```

5. **Try again:**
   ```cmd
   cd C:\Users\DELL\Desktop\Snake
   npm install
   ```

---

### Solution 2: Reinstall npm Only (Without Reinstalling Node)

If you don't want to reinstall Node.js:

1. **Open Command Prompt as Administrator:**
   - Press `Win + X`
   - Select "Command Prompt (Admin)" or "Windows PowerShell (Admin)"

2. **Remove npm:**
   ```cmd
   npm uninstall -g npm
   ```

3. **Reinstall npm:**
   ```cmd
   node install-npm.js
   ```

   Or use the standalone installer:
   ```cmd
   npm install -g npm@latest
   ```

---

### Solution 3: Use npx to Run npm Commands

If the above doesn't work, you can use npx (comes with Node.js):

```cmd
npx npm install
npx npm run build
```

---

### Solution 4: Use Yarn Instead (Alternative Package Manager)

If npm continues to have issues, use Yarn:

1. **Install Yarn:**
   ```cmd
   npm install -g yarn
   ```

   Or if npm doesn't work, download from [yarnpkg.com](https://yarnpkg.com/getting-started/install)

2. **Use Yarn instead of npm:**
   ```cmd
   yarn install
   yarn build
   ```

   (Works the same way as npm)

---

### Solution 5: Use nvm-windows (Node Version Manager)

If you have multiple Node.js versions or want better version management:

1. **Download nvm-windows:**
   - Go to [github.com/coreybutler/nvm-windows/releases](https://github.com/coreybutler/nvm-windows/releases)
   - Download `nvm-setup.exe`

2. **Install nvm-windows:**
   - Run the installer
   - Restart terminal

3. **Install Node.js via nvm:**
   ```cmd
   nvm install lts
   nvm use lts
   ```

4. **Verify:**
   ```cmd
   node --version
   npm --version
   ```

---

## Quick Fix Script

I've created a script to help. Try running:

```cmd
fix_npm.bat
```

---

## Verify Your Fix

After trying any solution above, verify:

```cmd
cd C:\Users\DELL\Desktop\Snake
npm --version
npm install
npm run build
```

All should work without errors.

---

## Still Having Issues?

If none of the above work:

1. **Check Node.js installation:**
   ```cmd
   where node
   where npm
   ```

2. **Check environment variables:**
   - Press `Win + Pause`
   - Advanced System Settings → Environment Variables
   - Make sure `C:\Program Files\nodejs\` is in PATH

3. **Clean reinstall:**
   - Uninstall Node.js from Control Panel
   - Delete `C:\Program Files\nodejs\` folder
   - Delete `%AppData%\npm` folder
   - Delete `%AppData%\npm-cache` folder
   - Reinstall Node.js from nodejs.org

---

## Recommended Action

**The easiest fix is Solution 1:** Reinstall Node.js from nodejs.org. This will fix npm automatically.

---

After fixing npm, continue with the build process:
```cmd
npm install
npm run build
python app.py
```

