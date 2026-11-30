# EventHub 🎉

> A comprehensive event management platform built with Flask for seamless event organization and ticket booking.
[![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-black?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

Live deployment links are unavailable as checked on 1 December 2026. Use the local setup instructions below.

## ✨ Key Highlights

- 🚀 **Deployment configuration** - Render configuration is included; provision and verify your own live instance before sharing it.
- 🔒 **Secure** - Bcrypt password hashing, CSRF protection
- 📱 **Responsive** - Mobile-friendly design
- ⚡ **Fast** - Optimized database queries with eager loading
- 🎨 **Modern UI** - Clean and intuitive interface
- 🔧 **Maintainable** - Well-structured codebase with comprehensive error handling

## 🚀 Features

### For Attendees 👥
- 🎫 **Browse Events** - Discover upcoming events with detailed information
- 💳 **Book Tickets** - Multiple payment options (Credit Card, PayPal, UPI)
- 📱 **Digital Pass** - QR code-based tickets with downloadable passes
- 🔔 **Reminders** - Set email/SMS reminders for events
- ✅ **Manage Tickets** - View, download, and cancel tickets easily
- 🎟️ **Ticket Types** - Choose from General, VIP, and other ticket categories

### For Organizers 🎪
- 📅 **Event Management** - Create, edit, and delete events
- 🏢 **Venue Management** - Add and manage event venues
- 🎤 **Speaker Management** - Assign speakers to events
- 🎟️ **Ticket Configuration** - Set ticket types, prices, and quantities
- 📊 **Dashboard** - Real-time analytics and ticket tracking
- ✓ **QR Scanner** - Verify and check-in attendees with QR codes
- 🤖 **AI Event Planner** - Smart event planning with budget breakdown

### For Administrators 🔐
- 👥 **User Management** - Full system access and control
- 🔐 **Organizer Management** - Add, edit, and remove organizers
- 📈 **System Analytics** - System-wide statistics and insights
- 🛡️ **Security** - Monitor and manage platform security

## 🛠️ Tech Stack

**Backend:**
- Python 3.11+
- Flask 3.0+ (Web Framework)
- SQLAlchemy 2.0+ (ORM with eager loading optimization)
- SQLite (Database)
- Flask-Migrate (Database Migrations)
- Bcrypt (Password Hashing)
- QRCode & Pillow (QR Code Generation)

**Frontend:**
- HTML5, CSS3, JavaScript
- Responsive Design
- Modern UI/UX
- Real-time form validation

**Deployment & DevOps:**
- Gunicorn (WSGI Server)
- Render (Cloud Platform)
- Git (Version Control)
- Automated CI/CD Pipeline

**Key Features:**
- ✅ Eager loading for optimized database queries
- ✅ Comprehensive error handling
- ✅ Production logging with rotating file handler
- ✅ Health check endpoint for monitoring
- ✅ Global error handlers (500, 404)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-499848?style=flat-square&logo=gunicorn&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)



## 👤 Demo Accounts

After running `create_admin_users.py`, you can login with these accounts:

| Role | Email | Password | Access Level |
|------|-------|----------|--------------|
| 👑 Administrator | admin@eventhub.com | Admin@123 | Full system access |
| 🎪 Organizer 1 | organizer1@eventhub.com | Org1@123 | Event management |
| 🎪 Organizer 2 | organizer2@eventhub.com | Org2@123 | Event management |

**Note:** Change these passwords in production!

## 🌐 Deployment

The application is production-ready and deployed on Render with optimized performance and error handling.


## 📊 Database Schema

### Core Models

**User**
- user_id (PK)
- name, email, password
- user_type (organizer/attendee/administrator)

**Event**
- event_id (PK)
- name, description, date, time
- location_id (FK → Venue)

**Venue**
- venue_id (PK)
- name, address, capacity, city, state, zip_code

**Ticket**
- ticket_id (PK)
- event_id (FK → Event)
- order_id (FK → Order)
- price, type, seat_number
- qr_token, short_code
- checked_in, checked_in_at

**Order**
- order_id (PK)
- user_id (FK → User)
- date, total_price
- payment_id (FK → Payment)

**Payment**
- payment_id (PK)
- order_id (FK → Order)
- payment_method, transaction_id

**Speaker**
- speaker_id (PK)
- name, bio
- event_id (FK → Event)

**TicketType**
- ticket_type_id (PK)
- event_id (FK → Event)
- type, price, quantity

**Reminder**
- reminder_id (PK)
- user_id (FK → User)
- event_id (FK → Event)
- remind_at, method, message, sent




**Made with ❤️ by Aryan Sandilya**

[![GitHub followers](https://img.shields.io/github/followers/aryan45sandilya?style=social)](https://github.com/aryan45sandilya)
[![GitHub stars](https://img.shields.io/github/stars/aryan45sandilya/EventHub?style=social)](https://github.com/aryan45sandilya/EventHub)

</div>

## Ticket deletion safeguards

Removing ticket types is restricted to administrators because the current event
schema does not record an owning organizer. Issued tickets are preserved: attempts
to delete a type with associated tickets return HTTP 409. Organizers can continue
managing ticket sales but cannot delete unscoped ticket types. Per-organizer event
ownership requires a database migration before it can be safely enabled.

Run `python -m unittest discover -s tests -v`. These checks execute the actual
deletion route body with database doubles; they do not connect to the hosted database.
Full database integration and browser tests remain separate deployment checks.

## File organization

Maintenance commands are in `scripts/`; run them from the repository root, for example `python -m scripts.check_database`. Historical diagnostics and the old deployment helper are in `archive/`. Application code, templates, static assets and migrations retain their existing locations.
