Software Requirements

Specification

for

خدماتي (Khadamati)

Version 1.0 approved

Prepared by [Author]

[Organization]

2025-11-30

Table of Contents

Table of Contents...........................................................................................................................ii
Revision History.............................................................................................................................ii
1. Introduction..............................................................................................................................1
1.1 Purpose..............................................................................................................................................1
1.2 Document Conventions.....................................................................................................................1
1.3 Intended Audience and Reading Suggestions...................................................................................1
1.4 Project Scope ....................................................................................................................................1
1.5 References.........................................................................................................................................1
2. Overall Description..................................................................................................................2
2.1 Product Perspective...........................................................................................................................2
2.2 Product Features................................................................................................................................2
2.3 User Classes and Characteristics ......................................................................................................2
2.4 Operating Environment.....................................................................................................................2
2.5 Design and Implementation Constraints ...........................................................................................2
2.6 User Documentation .........................................................................................................................2
2.7 Assumptions and Dependencies .......................................................................................................3
3. System Features .......................................................................................................................3
3.1 User Authentication (Signup/Login).................................................................................................3
3.2 Service Selection & Ordering ...........................................................................................................3
3.3 Location Selection (Map Integration)...............................................................................................4
3.4 Order Tracking..................................................................................................................................4
3.5 Admin Dashboard.............................................................................................................................4
4. External Interface Requirements ...........................................................................................4
4.1 User Interfaces ..................................................................................................................................4
4.2 Hardware Interfaces ..........................................................................................................................4
4.3 Software Interfaces ...........................................................................................................................4
4.4 Communications Interfaces ..............................................................................................................4
5. Other Nonfunctional Requirements.......................................................................................5
5.1 Performance Requirements ...............................................................................................................5
5.2 Safety Requirements .........................................................................................................................5
5.3 Security Requirements ......................................................................................................................5
5.4 Software Quality Attributes ..............................................................................................................5
6. Other Requirements ................................................................................................................5
Appendix A: Glossary ...................................................................................................................5
Appendix B: Analysis Models .......................................................................................................6
Appendix C: Issues List.................................................................................................................6

Revision History

Name             Date        Reason For Changes    Version
[Author Name]    2025-11-30  Initial Draft         1.0

Software Requirements Specification for Khadamati Page 1

1. Introduction

1.1 Purpose

The purpose of this document is to specify the software requirements for the **Khadamati (خدماتي)** web application, Version 1.0. This SRS covers the full scope of the system, including the user-facing interface for ordering utility services (Electricity, Water, Gas) and the administrative interface for managing orders.

1.2 Document Conventions

*   **Bold** text is used to highlight specific UI elements, key terms, or section headers.
*   Priorities for requirements are denoted as **High**, **Medium**, or **Low**.
*   The term "User" refers to the end-customer, while "Admin" or "Staff" refers to the service provider.

1.3 Intended Audience and Reading Suggestions

*   **Developers:** Refer to Sections 3 and 4 for implementation details.
*   **Project Managers:** Review Sections 1 and 2 for scope and overall description.
*   **Testers:** Use Section 3 (System Features) and Section 5 (Nonfunctional Requirements) to derive test cases.
*   **Users/Stakeholders:** Focus on Section 2 for product features and user characteristics.

1.4 Project Scope

**Khadamati** is a web-based service delivery platform designed to simplify the process of ordering essential utility services (Electricity, Water, Gas) for households in Iraq. The system allows users to create accounts, select services, specify quantities, pinpoint delivery locations via an interactive map, and track their order status in real-time. For service providers, it offers a dashboard to manage incoming orders and view revenue statistics. This aligns with the goal of modernizing utility service delivery and improving customer convenience.

1.5 References

*   *Testing Procedure Document* (TESTING_PROCEDURE.md) - Version 1.0
*   Django Documentation (https://docs.djangoproject.com/)
*   Leaflet JS Documentation (https://leafletjs.com/)

Software Requirements Specification for Khadamati Page 2

2. Overall Description

2.1 Product Perspective

Khadamati is a new, self-contained web application. It is built using the Django framework and is designed to operate as a standalone system. It integrates with external services for mapping (OpenStreetMap/Leaflet) but maintains its own user and order databases.

2.2 Product Features

*   **User Registration & Authentication:** Secure Signup and Login using mobile numbers.
*   **Service Catalog:** Browse and select from three core services: Electricity, Water, and Gas.
*   **Cost Calculator:** Automatic calculation of total cost based on unit price and quantity.
*   **Interactive Map:** Pinpoint delivery location using a drag-and-drop map marker.
*   **Order Management:** Place orders, view order history, and track current order status.
*   **Admin Dashboard:** Staff interface to view statistics, list orders, and update order statuses (e.g., Pending -> Processing -> Delivered).

2.3 User Classes and Characteristics

1.  **End User (Customer):**
    *   **Characteristics:** General public, potentially non-technical. Needs a simple, intuitive, and mobile-responsive interface (Arabic language).
    *   **Frequency:** Occasional use (when services are needed).
2.  **Administrator/Staff:**
    *   **Characteristics:** Service provider employees. Needs efficient tools to manage orders quickly.
    *   **Privileges:** Access to the Admin Dashboard, ability to change order statuses.

2.4 Operating Environment

*   **Server:** Python 3.10+, Django 5.x, SQLite (Development) / PostgreSQL (Production recommended).
*   **Client:** Any modern web browser (Chrome, Safari, Edge, Firefox) on Desktop or Mobile devices.
*   **Network:** Requires internet access for map tiles and external CSS/JS libraries.

2.5 Design and Implementation Constraints

*   **Language:** The primary interface language is **Arabic** (RTL layout).
*   **Framework:** Must use Django (Python).
*   **UI Library:** Tailwind CSS for styling.
*   **Map Provider:** Open Source maps (OpenStreetMap) to avoid API costs.
*   **Database:** Relational database model.

2.6 User Documentation

*   No formal user manual is required for the end-user due to the intuitive design.
*   A brief "How-to" guide for the Admin Dashboard will be provided to staff.

Software Requirements Specification for Khadamati Page 3

2.7 Assumptions and Dependencies

*   **Assumption:** Users have valid mobile numbers for registration.
*   **Assumption:** Internet connectivity is available at the user's location for map loading.
*   **Dependency:** Availability of OpenStreetMap tile servers for the map interface.
*   **Dependency:** Availability of Nominatim API for reverse geocoding addresses.

3. System Features

3.1 User Authentication (Signup/Login)

3.1.1 Description and Priority
Allows users to create accounts and log in securely. **Priority: High**.

3.1.2 Stimulus/Response Sequences
*   User clicks "Start" -> System shows Login/Signup options.
*   User enters Mobile/Password -> System validates and logs user in.

3.1.3 Functional Requirements
*   REQ-1: System shall accept Mobile Number as the unique username.
*   REQ-2: System shall not enforce strict password complexity rules (based on user feedback).
*   REQ-3: System shall require a Mobile Number and Password for login.
*   REQ-4: System shall redirect to the Dashboard upon successful login.

3.2 Service Selection & Ordering

3.2.1 Description and Priority
Allows users to choose a service and specify quantity. **Priority: High**.

3.2.2 Stimulus/Response Sequences
*   User selects "Electricity" -> System shows details and price.
*   User enters "50" -> System updates Total Cost.

3.2.3 Functional Requirements
*   REQ-5: System shall display unit price for each service (Electricity, Water, Gas).
*   REQ-6: System shall automatically calculate `Total Cost = Amount * Unit Price`.
*   REQ-7: System shall validate that the amount is a positive number.

3.3 Location Selection (Map Integration)

3.3.1 Description and Priority
Allows users to pinpoint their delivery location. **Priority: High**.

3.3.2 Stimulus/Response Sequences
*   User drags marker on map -> System updates hidden latitude/longitude fields.

3.3.3 Functional Requirements
*   REQ-8: System shall display an interactive OpenStreetMap.
*   REQ-9: System shall allow dragging a marker to set location.
*   REQ-10: System shall attempt to detect user's current location via Geolocation API.
*   REQ-11: System shall allow the text address field to be optional if coordinates are provided.

3.4 Order Tracking

3.4.1 Description and Priority
Allows users to monitor the status of their requests. **Priority: Medium**.

3.4.2 Stimulus/Response Sequences
*   User clicks "My Orders" -> System lists all previous orders.
*   User clicks an order -> System shows tracking stepper.

3.4.3 Functional Requirements
*   REQ-12: System shall display order status (Pending, Processing, Delivering, Completed).
*   REQ-13: System shall show estimated delivery time.

3.5 Admin Dashboard

3.5.1 Description and Priority
Allows staff to manage operations. **Priority: High**.

3.5.2 Stimulus/Response Sequences
*   Admin logs in -> System detects staff status -> Redirects to Admin Dashboard.
*   Admin changes status to "Completed" -> System updates database.

3.5.3 Functional Requirements
*   REQ-14: System shall calculate total revenue from completed orders.
*   REQ-15: System shall list recent orders with customer details.
*   REQ-16: System shall allow updating order status via a dropdown menu.

4. External Interface Requirements

4.1 User Interfaces
*   **Style:** Modern, clean, card-based layout using Tailwind CSS.
*   **Responsiveness:** Mobile-first design, fully responsive for desktop.
*   **Language:** Arabic (Right-to-Left).

4.2 Hardware Interfaces
*   N/A (Web-based application).

4.3 Software Interfaces
*   **Database:** SQLite (dev) for storing User, Service, and Order data.
*   **Map API:** Leaflet JS interfacing with OpenStreetMap tile servers.

4.4 Communications Interfaces
*   **HTTP/HTTPS:** Standard web traffic protocols.
*   **JSON:** Used for Nominatim API responses (Reverse Geocoding).

5. Other Nonfunctional Requirements

5.1 Performance Requirements
*   Pages should load within 2 seconds on standard 4G networks.
*   Map tiles should render smoothly during panning/zooming.

5.2 Safety Requirements
*   System should prevent SQL injection (handled by Django ORM).
*   Passwords must be hashed (handled by Django Auth).

5.3 Security Requirements
*   Admin Dashboard must be restricted to users with `is_staff=True`.
*   Users can only view their own orders, not others'.

5.4 Software Quality Attributes
*   **Usability:** Interface must be intuitive for non-technical users.
*   **Reliability:** Order data must be persistent and accurate.

6. Other Requirements
*   **Localization:** All user-facing text must be in Arabic.

Appendix A: Glossary
*   **SRS:** Software Requirements Specification.
*   **RTL:** Right-to-Left (text direction).
*   **ORM:** Object-Relational Mapping.

Appendix B: Analysis Models
*   (See Database Schema in `core/models.py`)

Appendix C: Issues List
*   TBD: Integration with SMS gateway for notifications.
*   TBD: Real-time driver tracking (Phase 2).

