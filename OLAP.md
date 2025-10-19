erDiagram
    FACT_PAYMENTS {
        int date_key
        int merchant_key
        int customer_key
        int payment_method_key
        int currency_key
        int geo_key
        int device_key
        int status_key
        float amount
        float amount_usd
        float fee_amount
        boolean is_success
        boolean is_refund
        boolean is_chargeback
        float fraud_score
    }

    DIM_DATE {
        int date_key PK
        date date
        string month
        string year
    }

    DIM_MERCHANT {
        int merchant_key PK
        string merchant_id
        string name
        string country
        string vertical
        string risk_tier
    }

    DIM_CUSTOMER {
        int customer_key PK
        string customer_id
        string segment
        string country
    }

    DIM_PAYMENT_METHOD {
        int payment_method_key PK
        string method_type
        string network
    }

    DIM_CURRENCY {
        int currency_key PK
        string code
        string symbol
    }

    DIM_GEO {
        int geo_key PK
        string country
        string region
        string city
    }

    DIM_DEVICE {
        int device_key PK
        string device_type
        string os
    }

    DIM_STATUS {
        int status_key PK
        string status
    }

    FACT_PAYMENTS ||--o{ DIM_DATE : "date_key"
    FACT_PAYMENTS ||--o{ DIM_MERCHANT : "merchant_key"
    FACT_PAYMENTS ||--o{ DIM_CUSTOMER : "customer_key"
    FACT_PAYMENTS ||--o{ DIM_PAYMENT_METHOD : "payment_method_key"
    FACT_PAYMENTS ||--o{ DIM_CURRENCY : "currency_key"
    FACT_PAYMENTS ||--o{ DIM_GEO : "geo_key"
    FACT_PAYMENTS ||--o{ DIM_DEVICE : "device_key"
    FACT_PAYMENTS ||--o{ DIM_STATUS : "status_key"
