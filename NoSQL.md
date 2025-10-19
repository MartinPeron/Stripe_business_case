erDiagram
    USER_INTERACTIONS {
        string _id
        string user_id
        string session_id
        datetime timestamp
        json actions
        json device
        json geo
    }

    FRAUD_LOGS {
        string _id
        string transaction_id
        string merchant_id
        datetime timestamp
        float fraud_score
        json signals
    }

    CUSTOMER_FEEDBACK {
        string _id
        string user_id
        datetime timestamp
        int rating
        string message
    }

    CUSTOMER {
        string user_id PK
    }

    MERCHANT {
        string merchant_id PK
    }

    TRANSACTION {
        string transaction_id PK
    }

    USER_INTERACTIONS }o--|| CUSTOMER : "user_id"
    CUSTOMER_FEEDBACK }o--|| CUSTOMER : "user_id"
    FRAUD_LOGS }o--|| MERCHANT : "merchant_id"
    FRAUD_LOGS }o--|| TRANSACTION : "transaction_id"
