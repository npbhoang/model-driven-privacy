## Requirements
* Python 3

## How to run it
```
pip install -r requirements.txt
mkdir db
sqlite3 db/minitwitplus.db -init schema.sql
export FLASK_APP=minitwit.py
flask run
```

