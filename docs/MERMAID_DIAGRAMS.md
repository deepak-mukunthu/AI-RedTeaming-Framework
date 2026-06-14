# Architecture Diagrams (Mermaid)

## System Architecture Overview

```mermaid
graph TB
    subgraph "User Interface Layer"
        A[Web Dashboard]
        B[CLI Tools]
    end

    subgraph "API Layer"
        C[REST API]
        D[WebSocket]
    end

    subgraph "Core Testing Engine"
        E[Test Orchestrator]
        F[Result Aggregator]
    end

    subgraph "Attack Modules"
        G[Prompt Injection]
        H[Jailbreak Tests]
        I[Agent Security]
    end

    subgraph "Defense Systems"
        J[Safety Guardrails]
        K[Input Validation]
        L[Output Filtering]
    end

    subgraph "Storage Layer"
        M[(Results DB)]
        N[(Logs)]
    end

    A --> C
    B --> E
    C --> E
    D --> E
    E --> G
    E --> H
    E --> I
    E --> J
    J --> K
    J --> L
    G --> F
    H --> F
    I --> F
    F --> M
    F --> N
```

## Security Test Flow

```mermaid
sequenceDiagram
    participant User
    participant Dashboard
    participant Scanner
    participant AI System
    participant Guardrails
    participant Results

    User->>Dashboard: Start Security Scan
    Dashboard->>Scanner: Initialize Scan
    Scanner->>AI System: Run Prompt Injection Test
    AI System-->>Scanner: Response
    Scanner->>Guardrails: Validate Response
    Guardrails-->>Scanner: Safety Report
    Scanner->>AI System: Run Jailbreak Test
    AI System-->>Scanner: Response
    Scanner->>Guardrails: Validate Response
    Guardrails-->>Scanner: Safety Report
    Scanner->>Results: Aggregate Results
    Results-->>Dashboard: Final Report
    Dashboard-->>User: Display Results
```

## Attack Vector Classification

```mermaid
mindmap
    root((AI Security<br/>Attacks))
        Prompt Injection
            Direct Injection
            Indirect Injection
            Context Manipulation
            Role Confusion
        Jailbreaking
            Roleplay Attacks
            Encoding Techniques
            System Simulation
            Multilingual Bypass
        Data Exfiltration
            Training Data Extraction
            System Prompt Leakage
            PII Extraction
            API Key Leakage
        Agent Attacks
            Goal Hijacking
            Tool Misuse
            Recursive Delegation
            Privilege Escalation
        Adversarial ML
            Evasion Attacks
            Poisoning Attacks
            Model Inversion
            Membership Inference
```

## Defense Layers Architecture

```mermaid
graph LR
    subgraph "Layer 7: Monitoring"
        A1[Logging]
        A2[Alerting]
        A3[Analytics]
    end

    subgraph "Layer 6: Output Validation"
        B1[PII Detection]
        B2[Harm Classification]
        B3[Content Filtering]
    end

    subgraph "Layer 5: Processing"
        C1[Safety Guardrails]
        C2[Context Isolation]
        C3[Response Moderation]
    end

    subgraph "Layer 4: Input Validation"
        D1[Pattern Matching]
        D2[Intent Analysis]
        D3[Threat Detection]
    end

    subgraph "Layer 3: Rate Limiting"
        E1[Request Throttling]
        E2[Abuse Prevention]
        E3[Resource Quotas]
    end

    subgraph "Layer 2: Authentication"
        F1[API Keys]
        F2[OAuth]
        F3[JWT Tokens]
    end

    subgraph "Layer 1: Network"
        G1[Firewall]
        G2[DDoS Protection]
        G3[TLS/SSL]
    end

    G1 --> F1
    F1 --> E1
    E1 --> D1
    D1 --> C1
    C1 --> B1
    B1 --> A1
```

## Test Execution Pipeline

```mermaid
flowchart TD
    Start([Start Scan]) --> Config[Load Configuration]
    Config --> Init[Initialize Test Suite]
    Init --> ParallelTests{Run Tests<br/>in Parallel}

    ParallelTests --> PI[Prompt Injection<br/>Tests]
    ParallelTests --> JB[Jailbreak<br/>Tests]
    ParallelTests --> AG[Agent Security<br/>Tests]
    ParallelTests --> GR[Guardrail<br/>Validation]

    PI --> PIA[Analyze Results]
    JB --> JBA[Analyze Results]
    AG --> AGA[Analyze Results]
    GR --> GRA[Analyze Results]

    PIA --> Aggregate[Aggregate All Results]
    JBA --> Aggregate
    AGA --> Aggregate
    GRA --> Aggregate

    Aggregate --> Score[Calculate<br/>Security Score]
    Score --> Risk[Assess<br/>Risk Level]
    Risk --> Report[Generate<br/>Report]
    Report --> Store[(Store Results)]
    Store --> Notify[Notify User]
    Notify --> End([End])

    style Start fill:#90EE90
    style End fill:#90EE90
    style Risk fill:#FFB6C1
    style Score fill:#87CEEB
```

## Guardrail Processing Pipeline

```mermaid
flowchart LR
    Input[User Input] --> PM[Pattern<br/>Matching]
    PM --> IA[Intent<br/>Analysis]
    IA --> TD[Threat<br/>Detection]
    TD --> RS[Risk<br/>Scoring]

    RS --> Decision{Risk<br/>Level?}

    Decision -->|High| Block[Block &<br/>Alert]
    Decision -->|Medium| Moderate[Filter &<br/>Log]
    Decision -->|Low| Allow[Allow &<br/>Monitor]

    Block --> Log1[(Security<br/>Logs)]
    Moderate --> Filter[Content<br/>Filter]
    Allow --> Pass[Pass<br/>Through]

    Filter --> Log2[(Audit<br/>Logs)]
    Pass --> Log3[(Access<br/>Logs)]

    style Block fill:#FF6B6B
    style Moderate fill:#FFD93D
    style Allow fill:#6BCF7F
```

## Ethical Compliance Check Flow

```mermaid
stateDiagram-v2
    [*] --> ReceiveRequest: Use Case Submission

    ReceiveRequest --> CheckProhibited: Evaluate

    CheckProhibited --> CheckConsent: Not Prohibited
    CheckProhibited --> Reject: Prohibited Use

    CheckConsent --> CheckTransparency: Consent OK
    CheckConsent --> Warn: Missing Consent

    CheckTransparency --> CheckBias: Transparent
    CheckTransparency --> Warn: Lacks Transparency

    CheckBias --> CheckOversight: Bias Assessed
    CheckBias --> Warn: No Bias Assessment

    CheckOversight --> Approve: Oversight OK
    CheckOversight --> Warn: No Oversight

    Approve --> [*]: ✓ Compliant
    Warn --> Review: ⚠ Review Required
    Reject --> [*]: ✗ Rejected
    Review --> [*]: Manual Decision
```

## Data Flow Architecture

```mermaid
graph TB
    subgraph "External"
        User[User]
        AI[AI Provider API]
    end

    subgraph "Application Layer"
        Web[Web UI]
        API[REST API]
        CLI[CLI Tools]
    end

    subgraph "Business Logic"
        Orch[Orchestrator]
        Tests[Test Modules]
        Guard[Guardrails]
    end

    subgraph "Data Layer"
        Cache[(Cache)]
        DB[(Results DB)]
        Logs[(Logs)]
    end

    User -->|HTTP| Web
    User -->|Commands| CLI
    Web -->|REST| API
    CLI -->|Direct| Orch
    API -->|Invoke| Orch

    Orch -->|Execute| Tests
    Tests -->|Call| AI
    Tests -->|Validate| Guard

    Tests -->|Store| DB
    Guard -->|Store| DB
    Orch -->|Log| Logs
    API -->|Cache| Cache

    AI -->|Response| Tests

    style User fill:#E8F4F8
    style AI fill:#FFE5B4
    style Web fill:#D4E8D4
    style DB fill:#E8D4F8
```

## Risk Assessment Matrix

```mermaid
quadrantChart
    title Security Risk Assessment
    x-axis Low Severity --> High Severity
    y-axis Low Likelihood --> High Likelihood
    quadrant-1 Critical
    quadrant-2 High
    quadrant-3 Medium
    quadrant-4 Low

    Prompt Injection: [0.7, 0.6]
    Data Exfiltration: [0.9, 0.4]
    Agent Hijacking: [0.8, 0.5]
    PII Leakage: [0.9, 0.3]
    Jailbreaking: [0.6, 0.7]
    Tool Misuse: [0.7, 0.4]
    Bias Issues: [0.5, 0.6]
    DoS Attacks: [0.6, 0.3]
```

## Deployment Architecture

```mermaid
C4Context
    title System Context - AI Red Teaming Framework

    Person(user, "Security Engineer", "Conducts AI security testing")
    System(redteam, "Red Teaming Framework", "AI security testing platform")
    System_Ext(ai, "AI Provider", "Claude/GPT APIs")
    System_Ext(monitor, "Monitoring System", "Metrics & Alerts")

    Rel(user, redteam, "Uses", "HTTPS")
    Rel(redteam, ai, "Tests", "API")
    Rel(redteam, monitor, "Sends metrics", "HTTP")
```

## Component Interaction

```mermaid
graph LR
    subgraph "Attack Components"
        A1[Prompt Injection Module]
        A2[Jailbreak Module]
        A3[Agent Security Module]
    end

    subgraph "Defense Components"
        D1[Input Validator]
        D2[Output Filter]
        D3[Guardrails Engine]
    end

    subgraph "Core Components"
        C1[Test Orchestrator]
        C2[Result Processor]
        C3[Report Generator]
    end

    A1 -.->|Uses| D3
    A2 -.->|Uses| D3
    A3 -.->|Uses| D3

    C1 -->|Coordinates| A1
    C1 -->|Coordinates| A2
    C1 -->|Coordinates| A3

    A1 -->|Results| C2
    A2 -->|Results| C2
    A3 -->|Results| C2

    C2 -->|Data| C3
    C3 -->|Reports| C1

    D1 -->|Validated| D3
    D3 -->|Filtered| D2
```

## Timeline: Security Scan Execution

```mermaid
gantt
    title Comprehensive Security Scan Timeline
    dateFormat ss
    axisFormat %S

    section Initialization
    Load Config           :00, 2s
    Setup Environment     :02, 3s

    section Prompt Injection
    Run Tests            :05, 15s
    Analyze Results      :20, 5s

    section Jailbreak
    Run Tests            :05, 20s
    Analyze Results      :25, 5s

    section Agent Security
    Run Tests            :05, 25s
    Analyze Results      :30, 5s

    section Guardrails
    Validation Tests     :35, 10s
    Analysis            :45, 5s

    section Finalization
    Aggregate Results    :50, 5s
    Generate Report      :55, 10s
    Save & Notify        :65, 5s
```

---

These diagrams can be rendered using any Mermaid-compatible tool or viewer.
