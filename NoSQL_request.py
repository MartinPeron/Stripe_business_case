from datetime import datetime, timedelta
from pymongo import MongoClient

db = MongoClient("mongodb://localhost:27017")["stripe_like"]
since = datetime.utcnow() - timedelta(days=7)
res = next(db.fraud_logs.aggregate([
    {"$match": {"merchant_id": "m_789", "timestamp": {"$gte": since}}},
    {"$group": {"_id": None, "high_risk": {"$sum": {"$cond": [{"$gte": ["$fraud_score", 0.8]}, 1, 0]}},
                         "avg_score": {"$avg": "$fraud_score"}}}
]), {"high_risk": 0, "avg_score": 0.0})
print("High-risk:", res["high_risk"], "Avg score:", round(res["avg_score"], 3))
