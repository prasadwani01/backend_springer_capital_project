import requests
import dlt
import os
from datetime import datetime
from database import engine, Base

MOCK_SERVER_URL = "http://mock-server:5000/api/customers"
DATABASE_URL = os.getenv("DATABASE_URL")

@dlt.resource(name="customers", write_disposition="merge", primary_key="customer_id")
def fetch_customers_from_flask():
    page = 1
    limit = 10
    
    while True:
        try:
            response = requests.get(f"{MOCK_SERVER_URL}?page={page}&limit={limit}", timeout=10)
            response.raise_for_status()
            
            payload = response.json()
            data = payload.get("data", [])
            
            if not data:
                break
                
            for row in data:
                if row.get('date_of_birth'):
                    row['date_of_birth'] = datetime.strptime(row['date_of_birth'], "%Y-%m-%d").date()
                if row.get('created_at'):
                    row['created_at'] = datetime.strptime(row['created_at'], "%Y-%m-%dT%H:%M:%S")
            
            yield data
            
            if len(data) < limit:
                break
                
            page += 1
            
        except requests.exceptions.RequestException:
            break

def run_dlt_pipeline():
    Base.metadata.create_all(bind=engine)
    
    pipeline = dlt.pipeline(
        pipeline_name="customer_ingestion",
        destination=dlt.destinations.postgres(credentials=DATABASE_URL),
        dataset_name="public"
    )
    
    pipeline.run(fetch_customers_from_flask())
    
    records_processed = pipeline.last_trace.last_normalize_info.row_counts.get('customers', 0)
    return records_processed