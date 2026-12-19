 <div align="center">

# ❄️ WarmthLink AI

### Intelligent Winter Aid Coordination

[![Live Application](https://img.shields.io/badge/🚀_LIVE_APPLICATION-Open_WarmthLink_AI-16A085?style=for-the-badge)](https://warmthlink-ai-1.onrender.com)

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/snehassneha4578-collab/WarmthLink-AI)
[![Render](https://img.shields.io/badge/Deployed_on-Render-46E3B7?style=for-the-badge&logo=render)](https://warmthlink-ai-1.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-DynamoDB-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)](https://aws.amazon.com/dynamodb/)

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=900&color=16A085&center=true&vCenter=true&width=750&lines=Technology+with+empathy.;Connecting+donors+with+communities.;Every+blanket+can+make+a+difference.;Small+acts.+Warmer+lives." alt="Animated WarmthLink AI introduction" />

**Small acts. Warmer lives.**

A community-driven platform that connects donors, shelters and volunteers to coordinate winter essentials, manage urgent requests and track deliveries.

[🌐 OPEN LIVE APPLICATION](https://warmthlink-ai-1.onrender.com) · [💻 VIEW SOURCE CODE](https://github.com/snehassneha4578-collab/WarmthLink-AI)

</div>

---

## 🌟 About the Project

Winter can be especially difficult for people without access to essential supplies. Donations may be available, but coordinating the right items with the right communities can be challenging.

**WarmthLink AI** brings donors, shelters and volunteers together through one digital platform.

It provides a structured workflow to register donations, submit requests, coordinate allocations, claim available items and track delivery completion.

The goal is simple: make winter-aid coordination more organized, transparent and accessible.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🎁 Donation Registration | Register blankets, jackets, sweaters, socks and other essentials. |
| 🏠 Shelter Requests | Submit item requirements with urgency levels. |
| 🎯 Intelligent Matching | Match available donations with requests using item type, urgency and location. |
| 🤝 Volunteer Claims | Allow volunteers to claim matched donations while preventing duplicate claims. |
| 📦 Partial Allocation | Allocate only the required quantity and preserve remaining inventory. |
| 🚚 Delivery Tracking | Record delivery completion and update inventory status. |
| 📊 Dashboard | View donation, request, availability and fulfilment summaries. |
| 📱 Responsive Interface | Access the application through a responsive web interface. |

## 🖥️ Live Application

<div align="center">

### Experience WarmthLink AI

[![Open Live Website](https://img.shields.io/badge/CLICK_HERE-OPEN_LIVE_APPLICATION-138D75?style=for-the-badge&logo=googlechrome&logoColor=white)](https://warmthlink-ai-1.onrender.com)

[**https://warmthlink-ai-1.onrender.com**](https://warmthlink-ai-1.onrender.com)

</div>

### API Health Check

[![API Health](https://img.shields.io/badge/API-Health_Check-2E86C1?style=flat-square)](https://warmthlink-ai-1.onrender.com/api/health)

[View API Health](https://warmthlink-ai-1.onrender.com/api/health) · [View Dashboard Summary](https://warmthlink-ai-1.onrender.com/api/summary)

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["🎁 Donor"] --> B["WarmthLink AI Web App"]
    C["🏠 Shelter"] --> B
    D["🤝 Volunteer"] --> B

    B --> E["FastAPI Backend"]
    E --> F[("SQLite Database")]
    E --> G[("Amazon DynamoDB")]

    E --> H["Donation Management"]
    E --> I["Request Matching"]
    E --> J["Volunteer Claims"]
    E --> K["Delivery Tracking"]

    H --> F
    I --> F
    J --> F
    K --> F

    F <--> G
```

## 🔄 How It Works

1. **Donate:** A donor registers available winter essentials.
2. **Request:** A shelter submits its requirements and urgency.
3. **Match:** The application identifies compatible donation and request records.
4. **Claim:** A volunteer claims an available allocation.
5. **Deliver:** The volunteer completes the delivery workflow.
6. **Update:** Remaining quantities and fulfilment status are updated.

### Example: Partial Allocation

A donor registers 5 blankets. A shelter requests 3 blankets.

- Initial donation: 5 blankets
- Allocated quantity: 3 blankets
- Remaining inventory: 2 blankets

The remaining 2 blankets stay available for another request.

## ☁️ AWS Cloud Integration

WarmthLink AI integrates with **Amazon DynamoDB** for cloud record synchronization and recovery.

| Component | Implementation |
|---|---|
| Cloud Provider | Amazon Web Services |
| Database | Amazon DynamoDB |
| AWS SDK | Boto3 |
| Region | Asia Pacific (Sydney) — `ap-southeast-2` |
| Table | `WarmthLinkAI` |
| Partition Key | `id` (String) |
| Billing Mode | PAY_PER_REQUEST |
| Application Backend | FastAPI |

### Cloud capabilities

- Synchronization of donation records.
- Synchronization of shelter requests.
- Volunteer claim and delivery updates.
- Startup recovery of donation and request records from DynamoDB into SQLite.

**Architecture note:** SQLite is the application's runtime database, with DynamoDB synchronization and recovery. AWS Lambda, API Gateway and SNS are not currently deployed components.

## 🛠️ Technology Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![Amazon DynamoDB](https://img.shields.io/badge/DynamoDB-4053D6?style=flat&logo=amazondynamodb&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat&logo=render&logoColor=black)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)

</div>

| Layer | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| Local Database | SQLite |
| Cloud Database | Amazon DynamoDB |
| Cloud SDK | Boto3 |
| Deployment | Render |
| Version Control | Git and GitHub |

## 📁 Project Structure

```text
WarmthLink-AI/
│
├── backend/
│   ├── main.py
│   ├── aws_store.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── infra/
│   └── AWS infrastructure planning
│
├── AI-TOOLS-AND-CREDITS.md
├── PROJECT-WRITEUP.md
├── .gitignore
└── README.md
```

## ⚙️ Run Locally

### Prerequisites

- Python 3
- pip
- AWS credentials with access to the configured DynamoDB table

### Installation

```powershell
# 1. Clone the repository
git clone https://github.com/snehassneha4578-collab/WarmthLink-AI.git

# 2. Enter the project directory
cd WarmthLink-AI

# 3. Create a virtual environment
py -m venv .venv

# 4. Install dependencies
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt

# 5. Configure AWS credentials securely
# Use an AWS profile or environment variables.
# Never commit credentials to GitHub.

# 6. Start the FastAPI application
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

### Environment Configuration

| Variable | Value |
|---|---|
| `AWS_REGION` | `ap-southeast-2` |
| `DYNAMODB_TABLE` | `WarmthLinkAI` |
| `AWS_ACCESS_KEY_ID` | Configure privately |
| `AWS_SECRET_ACCESS_KEY` | Configure privately |

Never publish AWS credentials, secret keys, `.env` files or database files in the repository.

## 🧪 Validation

The core application and DynamoDB workflows have been tested, including:

- Donation creation and synchronization.
- Shelter request creation and synchronization.
- Volunteer claims and partial allocation.
- Delivery completion and remaining inventory updates.
- DynamoDB record verification.
- Startup recovery into a fresh SQLite database.
- API health and summary endpoints.

## 🚀 Deployment

The application is deployed on Render.

- Hosting: Render Web Service
- Runtime: Python
- Application server: Uvicorn
- Database integration: Amazon DynamoDB
- Source branch: `main`

**Note:** The free Render instance may spin down after inactivity. The first request after inactivity can take longer to respond.

## 🔐 Security

- AWS credentials are configured through environment variables.
- Credentials must never be committed to source control.
- DynamoDB permissions should follow least-privilege access.
- Local database and environment files are excluded from version control.

## 🤝 Contributing

Contributions, suggestions and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test the affected workflows.
5. Submit a pull request with a clear description.

## 🎯 Project Vision

WarmthLink AI aims to demonstrate how accessible technology and cloud integration can improve coordination between people who want to help and communities that need support.

**Technology can connect people. Community can create warmth.**

---

<div align="center">

### ❄️ WarmthLink AI

**Small acts. Warmer lives.**

[🌐 Live Application](https://warmthlink-ai-1.onrender.com) · [💻 GitHub Repository](https://github.com/snehassneha4578-collab/WarmthLink-AI)

Made with care for communities that need warmth. ❤️

</div>
