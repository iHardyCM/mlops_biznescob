# src/io_sql.py
import urllib
from sqlalchemy import create_engine

def make_engine(odbc_str: str):
    enc = urllib.parse.quote_plus(odbc_str)
    return create_engine(f"mssql+pyodbc:///?odbc_connect={enc}", fast_executemany=True)
