## Repo Notes

### General 
powershell over cmd
$HOME for doing to the associated user

### Repo Strucutre
src/ - code
notes/ - notes
README.md project info

### Running scripts disabled on this system
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

### Creating a new file (ni means new item)
ni src\main.py, notes\01.md

### General pwsh commands
"-c is run string of code, -m is run module by name"
python -c "print('hi')" -> run the code print hi
print -m pip install pygame-ce -> run the module pip to install pygame-ce

### Docs
uv run python -m pydoc -b
https://pyga.me/docs/
F12 for definiton
Ctrl+Shift+Space for arguments when typing in brackets