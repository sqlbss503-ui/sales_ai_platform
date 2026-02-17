from sqlalchemy import create_engine
import urllib

# معلومات الاتصال
server = "192.168.0.50,1433"
database = "XLSOFT"
username = "sa"
password = "wared@2020"

# تحويل الـ connection string بطريقة SQLAlchemy تفهمها
params = urllib.parse.quote_plus(
    f"DRIVER={{ODBC Driver 18 for SQL Server}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={username};"
    f"PWD={password};"
    f"Encrypt=no;"
    f"TrustServerCertificate=yes;"
    f"Connection Timeout=5;"
)

# إنشاء engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text

engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}", pool_pre_ping=True)

# اختياري: Session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
