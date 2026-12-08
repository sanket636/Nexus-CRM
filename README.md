\# Nexus CRM – Customer Relationship Management System



A full-stack Customer Relationship Management (CRM) web application built using Python, Django, and PostgreSQL.



Nexus CRM helps businesses manage customers, leads, employees, tasks, sales, follow-ups, and notifications through a centralized dashboard.



\## 🚀 Features



\### 1. Dashboard

\- Overview of business activities.

\- Customer, lead, and employee statistics.

\- Pending task statistics.

\- Recent notifications.

\- Unread notification count.



\### 2. Customer Management

\- Add, view, update, and delete customers.

\- Customer information management.

\- Search and manage customer records.



\### 3. Lead Management

\- Create and manage leads.

\- Track lead status and priority.

\- Assign leads to users.

\- Search and filter leads.



\### 4. Employee Management

\- Employee profile management.

\- Department and designation details.

\- Employee status tracking.

\- Employee account management.



\### 5. Task Management

\- Create and assign tasks.

\- Set task priorities and due dates.

\- Track task status.

\- Manage task assignments.



\### 6. Sales Management

\- Manage sales records.

\- Track sales status and payment status.

\- Automatic total amount calculation.

\- Sales performance tracking.



\### 7. Follow-up Management

\- Schedule customer and lead follow-ups.

\- Manage calls, emails, meetings, and WhatsApp follow-ups.

\- Track follow-up status and priority.



\### 8. Notifications

\- Automatic notifications for assigned tasks.

\- Lead assignment notifications.

\- Sales assignment notifications.

\- Follow-up assignment notifications.

\- Mark notifications as read or delete them.



\### 9. Reports \& Analytics

\- Business performance statistics.

\- Monthly revenue analysis.

\- Sales overview charts.

\- Lead status charts.

\- Task performance charts.



\### 10. Authentication \& Authorization

\- User authentication.

\- Custom user model.

\- Role-based user management.

\- Login-protected application pages.



\## 🛠️ Technologies Used



\### Backend

\- Python

\- Django



\### Frontend

\- HTML5

\- CSS3

\- JavaScript

\- Bootstrap

\- Chart.js



\### Database

\- PostgreSQL



\### Development Tools

\- Visual Studio Code

\- Git

\- GitHub

\- Postman



\## 📁 Project Structure



```text

Nexus-CRM/

│

├── .gitignore

│

└── crm\_project/

&#x20;   │

&#x20;   ├── accounts/

&#x20;   ├── core/

&#x20;   ├── customers/

&#x20;   ├── dashboard/

&#x20;   ├── employees/

&#x20;   ├── followups/

&#x20;   ├── leads/

&#x20;   ├── notifications/

&#x20;   ├── sales/

&#x20;   ├── tasks/

&#x20;   ├── crm\_reports/

&#x20;   │

&#x20;   ├── config/

&#x20;   │

&#x20;   ├── templates/

&#x20;   │

&#x20;   ├── manage.py

&#x20;   └── create\_database.py

```



\## ⚙️ Installation \& Setup



\### Prerequisites



Make sure the following software is installed:



\- Python

\- PostgreSQL

\- Git



\### 1. Clone the Repository



```bash

git clone https://github.com/sanket636/Nexus-CRM.git

```



\### 2. Navigate to the Project Directory



```bash

cd Nexus-CRM/crm\_project

```



\### 3. Create a Virtual Environment



```bash

python -m venv .venv

```



\### 4. Activate Virtual Environment



Windows PowerShell:



```powershell

..\\.venv\\Scripts\\Activate.ps1

```



\### 5. Install Dependencies



```bash

pip install Django psycopg\[binary] python-dotenv

```



\### 6. Configure Environment Variables



Create a `.env` file inside the `crm\_project` directory.



Add your own database credentials and Django configuration:



```env

SECRET\_KEY=your\_django\_secret\_key

DEBUG=True



DB\_NAME=nexus\_crm\_db

DB\_USER=postgres

DB\_PASSWORD=your\_postgresql\_password

DB\_HOST=localhost

DB\_PORT=5432

```



\*\*Important:\*\* Never upload your `.env` file, database password, or Django secret key to GitHub.



\### 7. Create PostgreSQL Database



Create a PostgreSQL database named:



```text

nexus\_crm\_db

```



\### 8. Apply Migrations



```bash

python manage.py makemigrations

python manage.py migrate

```



\### 9. Create Superuser



```bash

python manage.py createsuperuser

```



\### 10. Run Development Server



```bash

python manage.py runserver

```



Open your browser:



```text

http://127.0.0.1:8000/

```



\## 🔐 Security



\- Environment variables are used for sensitive configuration.

\- Database credentials should never be committed.

\- Authentication is required for protected application pages.



\## 👨‍💻 Developer



\*\*Sanket Patil\*\*



\- GitHub: https://github.com/sanket636

\- LinkedIn: https://www.linkedin.com/in/sanket-vijaysinh-patil/



\## 📌 Project Status



Development Version – Core CRM modules implemented.



\---



⭐ If you find this project useful, consider giving it a star!

