erDiagram
    AGG_MERCHANT_DAY {
        int date_key
        int merchant_key
        float gross_amount_usd
        float net_amount_usd
        float fees_usd
        int tx_count
        float success_rate
        float refund_rate
        float chargeback_rate
        float avg_ticket
    }

    AGG_METHOD_DAY {
        int date_key
        int payment_method_key
        float gross_amount_usd
        int tx_count
        float auth_rate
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
    }

    DIM_PAYMENT_METHOD {
        int payment_method_key PK
        string method_type
        string network
    }

    AGG_MERCHANT_DAY ||--o{ DIM_DATE : date_key
    AGG_MERCHANT_DAY ||--o{ DIM_MERCHANT : merchant_key

    AGG_METHOD_DAY ||--o{ DIM_DATE : date_key
    AGG_METHOD_DAY ||--o{ DIM_PAYMENT_METHOD : payment_method_key
