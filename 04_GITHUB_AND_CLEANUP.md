# ArtVerse v7 — GitHub Setup & Version Cleanup

---

## Push v7 to GitHub (run in WSL)

### Step 1 — Create repo on GitHub
Go to https://github.com/new and create a repo named `artverse-v7` (public or private).

### Step 2 — Initialize and push from WSL
```bash
cd /home/ima/projects/artverse-v7

# Initialize git
git init
git add .
git commit -m "ArtVerse v7 — clean baseline, April 2026"

# Connect to GitHub (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/artverse-v7.git
git branch -M main
git push -u origin main
```

### Step 3 — Add .gitignore (keep sensitive files out)
```bash
cat << 'EOF' > /home/ima/projects/artverse-v7/.gitignore
__pycache__/
*.pyc
*.pyo
.env
*.log
.DS_Store
EOF
git add .gitignore && git commit -m "Add .gitignore"
git push
```

### Future updates (after making changes)
```bash
cd /home/ima/projects/artverse-v7
git add .
git commit -m "Describe what you changed"
git push
```

---

## Version Cleanup — What to Keep vs Delete

### ✅ KEEP (your working version)
```
/home/ima/projects/artverse-v7/    ← ACTIVE — keep forever
```

### ✅ KEEP as backup (for now — 1 week grace period)
```
/home/ima/projects/artverse-v6/    ← STABLE backup — keep until v7 confirmed stable
```

### ❌ SAFE TO DELETE (old broken versions)
```bash
# Only run this AFTER confirming v7 works perfectly for a few days
rm -rf /home/ima/projects/artverse-v5/
rm -rf /home/ima/projects/artverse-v4/
rm -rf /home/ima/projects/artverse-v3/
# etc for any earlier versions
```

### Check what project folders exist first:
```bash
ls /home/ima/projects/
```

### How much space you'd reclaim:
```bash
du -sh /home/ima/projects/*/
```

---

## When Is It Safe to Delete Old Versions?

Delete an old version when ALL of these are true:
1. ✅ v7 runs without errors for 2+ days
2. ✅ v7 is pushed to GitHub (you have a cloud backup)
3. ✅ The homepage, feeds page, and admin all work correctly
4. ✅ You've added at least one artist via the admin form successfully

Rule of thumb: **keep v6 for one week, then delete it**.
The GitHub repo is your real backup — local old folders just waste space.

---

## Disk Space Check Commands
```bash
# Total WSL disk usage
df -h ~

# Per-project sizes
du -sh /home/ima/projects/*/

# Largest files in v6 (before deleting)
find /home/ima/projects/artverse-v6 -type f -printf '%s %p\n' | sort -rn | head -20
```
