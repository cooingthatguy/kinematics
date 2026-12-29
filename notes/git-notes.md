## Git notes

### Prepare Repo
git-init

### Rename Master to Main
git branch -m master main

### Detect Changes
git status 

### Stage Files
git add .
git add README.md notes/git-notes.md

### Commit Changes
git commit -m "commit message"

### Move between repos
git branch -m main

### Connect online repo
git remote add origin https://github.com/YOUR_USERNAME/kinematics.git
git remote set-url origin https://github.com/cooingthatguy/kinematics.git

### Check repo connection
git remote -v

### Push changes to online
git push -u origin main

### See commits
git log --oneline

### Revert commit
git revert <id>
git revert 03b7987