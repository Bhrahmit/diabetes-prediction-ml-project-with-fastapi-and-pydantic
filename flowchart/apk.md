##FLOWCHART

```mermaid
flowchart TD
    A[🏠 User Opens Web Interface<br/>index.html] --> B[📝 User Fills Health Information Form]
    B --> C{📊 Height & Weight<br/>Available?}
    C -->|Yes| D[🧮 Calculate BMI<br/>BMI = weight/height²]
    C -->|No| E[❌ Show BMI as Hidden]
    D --> F[📱 Display BMI & Category<br/>Real-time on Frontend]
    E --> G[✅ Form Validation]
    F --> G
    G --> H{🔍 All Required Fields<br/>Completed?}
    H -->|No| I[⚠️ Show Validation Errors]
    I --> B
    H -->|Yes| J[🚀 User Clicks Predict Button]
    J --> K[⏳ Show Loading State<br/>Disable Button]
    K --> L[📡 Frontend Makes POST Request<br/>to /predict]
    L --> M[🎯 FastAPI Receives Request<br/>predict_result in app_py]
    M --> N[📋 Convert User Input to Dictionary]
    N --> O[🔄 Data Preprocessing<br/>preprocess_input function]
    O --> P[📊 Create DataFrame from Input]
    P --> Q[🔢 Reorder Columns to Match Training]
    Q --> R[🏷️ Encode Categorical Variables]
    R --> S[👤 Gender Encoding<br/>female:0, male:1, other:2]
    S --> T[🚬 Smoking History Encoding<br/>never:0, noinfo:1, current:2, former:3]
    T --> U[✅ Handle Missing Values<br/>Set defaults for optional fields]
    U --> V[🤖 Load Pre-trained Model<br/>diabetes_model.pkl]
    V --> W[🔮 Model Makes Prediction<br/>SVM with Linear Kernel]
    W --> X[📊 Model Processing Steps:\n1. StandardScaler for numerical features\n2. OrdinalEncoder for categorical features\n3. SVM Classification]
    X --> Y[🎯 Get Prediction Result<br/>0 = No Diabetes\n1 = Diabetes]
    Y --> Z[📤 Return JSON Response<br/>prediction + message]
    Z --> AA[📨 Frontend Receives Response]
    AA --> BB{🔍 Check Prediction Value}
    BB -->|prediction=1| CC[🔴 High Diabetes Risk<br/>Show Danger Alert\nRed background, warning icon]
    BB -->|prediction=0| DD[🟢 Low Diabetes Risk<br/>Show Success Alert\nGreen background, check icon]
    CC --> EE[💡 Display Recommendation<br/>Consult healthcare professional]
    DD --> FF[💡 Display Recommendation<br/>Maintain healthy lifestyle]
    EE --> GG[🎉 Show Final Result to User]
    FF --> GG
    GG --> HH[🔄 User Can Make Another Prediction]
    HH --> B
    %% Error Handling Flow
    L -->|Network Error| II[❌ Connection Error<br/>Show error message]
    M -->|Server Error| JJ[❌ Server Error<br/>HTTP 500 response]
    O -->|Data Error| KK[❌ Preprocessing Error<br/>Invalid data format]
    V -->|Model Error| LL[❌ Model Loading Error<br/>Missing model file]
    II --> MM[🔄 Reset Form State<br/>Enable predict button]
    JJ --> MM
    KK --> MM
    LL --> MM
    MM --> B
    %% Model Training Flow (Background Process)
    NN[📚 Training Data<br/>diabetes_prediction_dataset.csv] --> OO[🔄 Data Preprocessing<br/>model_py]
    OO --> PP[📊 Feature Engineering<br/>StandardScaler + OrdinalEncoder]
    PP --> QQ[🤖 Train SVM Model<br/>Linear Kernel]
    QQ --> RR[💾 Save Model Pipeline<br/>diabetes_model.pkl]
    RR --> V
    %% Styling
    classDef userInterface fill:#e1f5fe,stroke:#0277bd,stroke-width:2px
    classDef processing fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef model fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px
    classDef error fill:#ffebee,stroke:#c62828,stroke-width:2px
    classDef success fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef warning fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    class A,B,F,I,J,K,AA,GG,HH userInterface
    class C,D,G,H,L,M,N,O,P,Q,R,S,T,U,Z,BB processing
    class V,W,X,Y,NN,OO,PP,QQ,RR model
    class II,JJ,KK,LL,MM error
    class DD,FF success
    class CC,EE warning
