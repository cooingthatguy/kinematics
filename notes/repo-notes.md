## Repo Notes

### General 
powershell over cmd
$HOME for doing to the associated user

### Repo Strucutre
src/ - code
notes/ - notes
README.md project info

git remote add origin https://github.com/YOUR_USERNAME/kinematics.git

**push changes to online**
git push -u origin main

**create venv**
python -m venv .venv

**activate venv**
.venv\Scripts\Activate.ps1

**running scripts disabled on this system**
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

**deactivate venv**
deactivate

**python ver**
python --version

**install package into active venv, this one pygame-ce is the special package**
python -m pip install pygame-ce

**write installed versions into requirements.txt**
python -m pip freeze > requirements.txt

**create file, ni is new item**
ni src\main.py, notes\01.md

"-c is run string of code, -m is run module by name"
python -c "print('hi')" -> run the code print hi
print -m pip install pygame-ce -> run the module pip to install pygame-ce