from fastapi import APIRouter
from sqlalchemy import text
from app.db.database import engine

router = APIRouter()

@router.get("/api/dashboard/today")
def dashboard_today():
    query = text("""
        SELECT 
            SUM(l.totalnetttc) AS Sales,
            SUM(l.marge) AS Profit,
            COUNT(DISTINCT p.codeticket) AS InvoiceCount
        FROM X_LIGNE l
        JOIN X_PIECE p ON l.refticket = p.nticket
        WHERE CAST(l.dateticket AS DATE) = CAST(GETDATE() AS DATE)
    """)
    
    with engine.connect() as conn:
        result = conn.execute(query).fetchone()
    
    return {
        "SalesToday": float(result.Sales) if result.Sales else 0,
        "ProfitToday": float(result.Profit) if result.Profit else 0,
        "InvoiceCount": int(result.InvoiceCount) if result.InvoiceCount else 0
    }
