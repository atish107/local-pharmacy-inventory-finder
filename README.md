# MediNear — Smart Local Pharmacy Finder & Medicine Availability Platform

> **“Find Your Medicine. Find Your Pharmacy.”**

MediNear is a modern, responsive full-stack web and mobile application designed to bridge the gap between patients, local pharmacies, and healthcare administrators. Built with accessibility at its core, it enables elderly users and individuals who are less comfortable with technology to find essential medications quickly, compare local prices, view verified pharmacies, and reserve medicines with guaranteed local availability.

---

## 🌟 Key Capabilities & Highlights

### 1. Multi-Role Healthcare Architecture
- **👤 Customer Role**:
  - Live medicine search by brand name, generic name, category, dosage, or form.
  - Interactive Leaflet map with status-colored pins (Green = In Stock, Yellow = Limited Stock, Red = Out of Stock, Blue = Selected).
  - Voice search powered by Web Speech API with audio wave visualization.
  - Smart prescription scanner simulation with automated medicine extraction.
  - Real-time price comparison indicators (*"Lowest Price in Area!"*, *"-15% below area average"*).
  - Multi-step reservation flow (Store Pickup vs. Home Delivery).
  - Exclusive **MEDI5** 5% welcome coupon with single-use validation per account.
  - Medicine availability alerts & unlisted medicine request submission.
  - Turn-by-turn route preview with estimated driving and walking times, plus direct integration with Google Maps and Apple Maps.

- **🏥 Pharmacy / Medical Store Portal**:
  - Store profile management (hours, verified license number, address, contacts, delivery radius).
  - Live inventory manager with stock counters, price controls, discount tags, Rx requirements, and min/max stock thresholds.
  - Bulk CSV / Excel inventory import with instant parsing.
  - Real-time customer reservation requests: Accept, Reject, Mark Ready for Pickup, and Mark Handed Over.
  - Customer inquiry inbox and direct responses.
  - Review monitoring and official pharmacy owner replies.
  - Comprehensive store analytics: Most searched medications, low stock alerts, revenue summary, and customer footfall.

- **🛡️ Super Admin Portal**:
  - Pharmacy verification and credential review (e.g. state license audits, approving pending stores like St. Jude Community Chemist).
  - Master medicine catalog and health category management.
  - Review moderation with one-click inappropriate content removal.
  - Coupon management (monitor MEDI5 performance, create custom promo codes with minimum purchase rules).
  - System banner broadcasts and announcements (e.g., Seasonal Flu Vaccine Drive).
  - Audit logging tracking all logins, inventory shifts, and verification changes.

### 2. Accessibility for Elderly & Visually Impaired Users
- **Senior Large Font Mode**: One-click toggle that scales typography, button hitboxes, and input targets to WCAG AAA standards.
- **High Contrast Mode**: Ensures crisp black-and-white contrast for high legibility in sunny or low-vision conditions.
- **Voice Search**: Hands-free voice dictation with fallback sample triggers.
- **One-Tap Location**: Automatically pinpoints customer coordinates without requiring manual typing.
- **Mobile Device Frame Preview**: Toggle between full responsive web view and simulated iPhone phone frame right in the browser.

---

## 🛠️ Backend Architecture & Persistence

MediNear is equipped with a high-performance **Python/Flask** REST API backed by an **SQLite 3** relational database (`backend/medinear.db`).

### Key Backend Features:
- **Unified Single-Port Hosting**: Serves the REST API (`/api/...`) and the frontend SPA (`/`, `/css/`, `/js/`, `/assets/`) simultaneously.
- **Relational SQLite Schema**:
  - `users`: Authentication, profile data, roles, used coupon history.
  - `pharmacies`: Dispensary metadata, coordinates, verification status, contact info, operating hours.
  - `medicines`: Master pharmaceutical catalog, dosage forms, Rx requirements, base prices.
  - `inventory`: Real-time stock counts, price overrides, min alert thresholds per pharmacy.
  - `reservations`: End-to-end customer order history, applied coupon calculations, pickup instructions.
  - `coupons`: Active promotion codes (e.g. `MEDI5`, `HEALTH10`), discount percentages, maximum discounts, minimum purchase rules.
  - `reviews`: Customer ratings, reviews, and official pharmacy manager replies.
  - `inquiries`: Direct customer-to-pharmacy messaging and inquiry responses.
  - `unlisted_requests`: Requests submitted for medications not currently stocked in the area.
  - `announcements`: Platform-wide public health announcements and promotional banners.
  - `audit_logs`: Immutable audit trail of all platform activities, status changes, and authentications.
- **Real-Time Client Sync**: The frontend reactive store (`js/store.js`) automatically hydrates from `/api/bootstrap` on load and keeps SQLite synchronized across all role operations, while preserving offline localStorage resilience.

### REST API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Service health check and system status |
| `GET` | `/api/bootstrap` | Single-roundtrip complete state hydration for instant load |
| `POST` | `/api/auth/login` | Authenticate customer, pharmacy manager, or administrator |
| `POST` | `/api/auth/register` | Register new customer account or pharmacy dispensary |
| `GET` | `/api/medicines` | Query & filter medicines with live area price comparison & distances |
| `POST` | `/api/medicines` | Add medication to master catalog (admin) |
| `GET` | `/api/pharmacies` | List pharmacies with GPS distance calculation |
| `GET` | `/api/pharmacies/<id>` | Retrieve pharmacy profile, full inventory, and reviews |
| `PUT` | `/api/pharmacies/<id>` | Update pharmacy operating hours, delivery fees, and details |
| `PUT` | `/api/pharmacies/<id>/verify` | Verify or reject state pharmacy license (admin) |
| `PUT` | `/api/pharmacies/<id>/inventory/<med_id>` | Update medicine stock, price, and alert thresholds |
| `POST` | `/api/pharmacies/<id>/inventory/csv` | Bulk CSV inventory file import |
| `GET` | `/api/coupons` | List active promotional discount vouchers |
| `POST` | `/api/coupons/validate` | Validate coupon code against subtotal and user eligibility |
| `POST` | `/api/coupons` | Create promotional coupon (admin) |
| `PUT` | `/api/coupons/<code>/toggle` | Toggle coupon status between active and inactive |
| `GET` | `/api/reservations` | List reservations (filterable by customer or pharmacy) |
| `POST` | `/api/reservations` | Create reservation with automatic coupon application & stock deduction |
| `PUT` | `/api/reservations/<id>/status` | Update reservation lifecycle status & pickup instructions |
| `GET` | `/api/reviews` | List customer reviews for pharmacies |
| `POST` | `/api/reviews` | Submit verified customer review & recalculate pharmacy rating |
| `PUT` | `/api/reviews/<id>/reply` | Pharmacy owner official reply to review |
| `DELETE`| `/api/reviews/<id>` | Admin moderation & inappropriate review removal |
| `GET` | `/api/inquiries` | List customer inquiries for pharmacy |
| `POST` | `/api/inquiries` | Submit inquiry to local pharmacy |
| `PUT` | `/api/inquiries/<id>/reply` | Pharmacy manager reply to customer inquiry |
| `GET` | `/api/unlisted-requests` | List unlisted medicine requests |
| `POST` | `/api/unlisted-requests` | Customer submission for unavailable medicines |
| `GET` | `/api/announcements` | Retrieve active health banners & announcements |
| `POST` | `/api/announcements` | Publish system announcement banner (admin) |
| `GET` | `/api/audit-logs` | Retrieve platform audit trail (admin) |

---

## 🚀 Quick Start Guide

### 1. Launching the Full-Stack Server
Run the unified server with Python:

```powershell
cd "c:\Users\Inspiron 7373\Desktop\project"
.venv\Scripts\python server.py --port 8080
```

Open your browser and navigate to:
```
http://localhost:8080/
```

*(The top bar will show **🟢 Backend API (SQLite)** confirming the live backend database connection).*

---

## 🧪 Testing the Project

MediNear includes an automated test suite comprising **25 backend unit & integration tests** and **full-stack browser end-to-end tests** executed via Microsoft Edge CDP.

### Running All Tests:
```powershell
.venv\Scripts\python run_tests.py
```
Or directly with pytest:
```powershell
.venv\Scripts\pytest tests/ -v
```

### Test Coverage Highlights:
- **Backend REST API Suite (`tests/test_backend_api.py`)**:
  - Database schema initialization & seed data migrations.
  - Multi-role authentication (Customer, Pharmacy Manager, Super Admin) & credential validation.
  - Medicine search, filtering, and area price comparison math.
  - Pharmacy profile updates, license verification approval flow.
  - Inventory updates, stock threshold state transitions (`in_stock` / `limited_stock` / `out_of_stock`), and CSV bulk sync.
  - Coupon rules engine: percentage calculation, maximum discount cap, minimum purchase threshold, single-use `MEDI5` enforcement.
  - Reservation creation, automatic inventory deduction, coupon usage recording, and pickup status updates.
  - Review posting, pharmacy rating recalculation, owner replies, and admin moderation.
  - Customer inquiry workflows and unlisted medicine requests.
- **Full-Stack Headless E2E Browser Suite (`tests/test_frontend_e2e.py`)**:
  - Live server startup and browser CDP attachment.
  - Reactive store bootstrap verification (`window.medinearStore.backendConnected === true`).
  - DOM rendering for customer home view, pharmacy dashboard, and admin portal.
  - Interactive search execution and live results validation.
  - End-to-end reservation checkout flow verifying persistence into SQLite.

---

## ⚡ Quick Demo Accounts

Test any role instantly using the top utility bar selector or clicking **"Sign In / Switch"**:

| Role | Name | Identifier | Password | Access Details |
| :--- | :--- | :--- | :--- | :--- |
| **Customer** | Sarah Jenkins | `sarah.jenkins@example.com` | `medinear2026` | Has unused `MEDI5` welcome coupon, order history, and saved favorites. |
| **Pharmacy** | Dr. Robert Lang | `manager@apollopharmacy.com` | `medinear2026` | Full manager access to Apollo Care Pharmacy (24/7 store). |
| **Admin** | Dr. Helen Vance | `admin@medinear.health` | `medinear2026` | Super Administrator with verification queue and audit logs. |

---

## 🏷️ Welcome Coupon: MEDI5

Every registered customer receives the welcome coupon:
> **MEDI5 — Get 5% off your first purchase**
- **Discount**: 5% off total reservation subtotal.
- **Rules**: Valid for the customer's first purchase across all participating pharmacies.
- **Status Tracking**: Automatically displays as *Available*, *Applied*, *Used*, or *Expired*.

---

## 📁 Project Structure

```
project/
├── index.html                   # Single page application host & responsive navigation
├── server.py                    # Unified backend server (Flask REST API + static app)
├── run_tests.py                 # Automated test runner script
├── requirements.txt             # Python dependencies (Flask, pytest, websockets)
├── css/
│   └── styles.css               # Theme, accessibility modes, Leaflet pin animations, phone frame
├── js/
│   ├── data.js                  # Client seed data & offline fallback
│   ├── store.js                 # Reactive store, REST API sync, search & distance math
│   ├── app.js                   # App controller, navigation router, accessibility toggles
│   └── components/
│       ├── auth.js              # Auth modal, registration with location perm & MEDI5 coupon
│       ├── customer.js          # Search, filters, deals, voice search, prescription scanner
│       ├── map.js               # Leaflet map, custom colored pins, route polyline, directions
│       ├── pharmacyDetail.js    # Store profile, in-store inventory search, customer reviews
│       ├── reservation.js       # Checkout modal, MEDI5 discount calculation, order pass
│       ├── pharmacyDashboard.js # Store manager portal, stock updater, CSV import, orders
│       └── adminDashboard.js    # Super Admin portal, license verification, master catalog
├── backend/
│   ├── __init__.py              # Backend package initializer
│   ├── app.py                   # Flask REST API endpoints & static file hosting
│   ├── models.py                # SQLite schema, connection pool & seed migrations
│   ├── seed_data.json           # Extracted seed dataset (pharmacies, medicines, categories)
│   └── medinear.db              # Relational SQLite database
└── tests/
    ├── __init__.py              # Tests package initializer
    ├── test_backend_api.py      # 25 comprehensive REST API integration tests
    └── test_frontend_e2e.py     # Full-stack headless browser CDP automation tests
```

---

## ⚖️ Medical Notice
*This application helps users locate pharmacies and compare medicine availability. It does not replace advice from a qualified doctor or pharmacist. Prices and stock status may change; please confirm with the pharmacy before visiting.*
