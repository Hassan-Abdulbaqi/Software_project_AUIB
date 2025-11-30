Testing Procedure Document

Project: خدماتي (Khadamati) Services App
Document Revision History

Version | Date       | Description   | Author
--------|------------|---------------|-------------
1.0     | 2025-11-30 | Initial Draft | Akhdam . Taif . Hassan

Table of Contents

1.  Introduction
    1.1 Purpose
    1.2 Scope
    1.3 Document Overview
2.  Test Environment
    2.1 Hardware Requirements
    2.2 Software Requirements
    2.3 Network Configuration
3.  Test Cases
    3.1 Test Case 1: User Registration (Signup)
    3.2 Test Case 2: User Login
    3.3 Test Case 3: Service Selection (Electricity/Water/Gas)
    3.4 Test Case 4: Location Selection (Map Integration)
    3.5 Test Case 5: Order Checkout
    3.6 Test Case 6: Order Tracking
    3.7 Test Case 7: Admin Dashboard Management
4.  Test Execution
    4.1 Pre-conditions
    4.2 Test Execution Steps
    4.3 Expected Results
    4.4 Actual Results
    4.5 Pass/Fail Criteria
5.  Defect Management
    5.1 Logging Defects
    5.2 Defect Life Cycle
    5.3 Severity and Priority
6.  Test Sign-off
    6.1 Criteria for Test Sign-off
    6.2 Test Summary Report
7.  Appendix
    7.1 Glossary
    7.2 Acronyms
    7.3 References

---

1. Introduction

1.1 Purpose

The purpose of this document is to outline the testing procedures for the **Khadamati Services App**. It provides a comprehensive guide for testing activities to ensure the quality, reliability, and usability of the application, focusing on user authentication, service ordering, location services, and administrative functions.

1.2 Scope

This document covers the functional and non-functional testing activities from test planning to test sign-off for the Khadamati Services App. It includes:
*   User Authentication (Signup/Login)
*   Service Catalog Navigation
*   Order Placement Workflow
*   Map-based Location Selection
*   Order Tracking System
*   Staff/Admin Dashboard Operations

1.3 Document Overview

This document is organized into sections that cover different aspects of the testing process. Readers are encouraged to refer to specific sections based on their roles and responsibilities in the testing phase.

2. Test Environment

2.1 Hardware Requirements

*   **Server/Development Machine:** Processor: Intel Core i5 or higher (or equivalent), RAM: 8GB minimum, Storage: 256GB SSD recommended.
*   **Client Devices:** 
    *   Desktop/Laptop (Windows/Mac/Linux) with modern web browser.
    *   Mobile Devices (Android/iOS) for responsive testing.

2.2 Software Requirements

*   **Operating System:** Windows 10/11, macOS, or Linux.
*   **Web Server:** Django Development Server (Runserver) for local testing.
*   **Database:** SQLite (default for development).
*   **Web Browsers:** Google Chrome (latest), Mozilla Firefox (latest), Microsoft Edge.
*   **Dependencies:** Python 3.10+, Django 5.x, Django-Tailwind.

2.3 Network Configuration

*   Localhost environment (127.0.0.1:8000).
*   Active internet connection required for:
    *   OpenStreetMap (Leaflet) tiles loading.
    *   Nominatim Reverse Geocoding API calls.
    *   Tailwind CSS CDN loading (if not locally compiled).

3. Test Cases

3.1 Test Case 1: User Registration (Signup)

*   **Description:** Verify that a new user can create an account with valid mobile number, username, and full name.
*   **Input Data:** Mobile: "07701234567", Username: "UserTest1", Full Name: "Test User", Password: "password123".
*   **Expected Outcome:** Account is created successfully, and user is redirected to the dashboard automatically logged in.

3.2 Test Case 2: User Login

*   **Description:** Verify that an existing user can log in with valid credentials.
*   **Input Data:** Mobile: "07701234567", Password: "password123".
*   **Expected Outcome:** User is authenticated and redirected to the main Dashboard.

3.3 Test Case 3: Service Selection

*   **Description:** Verify navigation to service details and cost calculation.
*   **Steps:** Click "Electricity" -> Enter amount "100".
*   **Expected Outcome:** Total cost updates dynamically (e.g., 100 * 200 = 20,000 IQD) and "Next" button proceeds to Location page.

3.4 Test Case 4: Location Selection (Map Integration)

*   **Description:** Verify map interaction and location pinning.
*   **Steps:** 
    1.  Allow browser geolocation (optional).
    2.  Drag map marker to specific street in Baghdad.
    3.  Observe "Location Address" text area.
*   **Expected Outcome:** 
    *   Map loads correctly without watermarks.
    *   Dragging marker updates hidden latitude/longitude fields.
    *   Address text area auto-fills (reverse geocoding) or allows manual entry.

3.5 Test Case 5: Order Checkout

*   **Description:** Verify final order summary and submission.
*   **Steps:** Select "Cash" payment -> Add Note "Near the big tree" -> Click "Confirm Order".
*   **Expected Outcome:** Order is saved with status "Pending", and user is redirected to the "My Orders" list.

3.6 Test Case 6: Order Tracking

*   **Description:** Verify user can see the status of their order.
*   **Steps:** Go to "My Orders" -> Click on the recent order.
*   **Expected Outcome:** Tracking page displays correct status (e.g., Pending), delivery time estimate, and visual stepper showing progress.

3.7 Test Case 7: Admin Dashboard Management

*   **Description:** Verify staff can view stats and change order status.
*   **Pre-condition:** Logged in as Superuser/Staff.
*   **Steps:** Navigate to Admin Dashboard -> Locate Test Order -> Change status to "Processing".
*   **Expected Outcome:** 
    *   Stats (Revenue/Total Orders) update correctly.
    *   Order status changes in database.
    *   User's tracking page reflects the new status.

4. Test Execution

4.1 Pre-conditions

*   Django server must be running (`python manage.py runserver`).
*   Database migrations must be applied.
*   Initial seed data (Services: Electricity, Water, Gas) must be present.
*   Superuser account must exist for Admin testing.

4.2 Test Execution Steps

1.  Open web browser and navigate to `http://127.0.0.1:8000/`.
2.  Follow the flow for **Test Case 1** (Signup).
3.  Proceed through **Test Cases 3, 4, and 5** to place an order.
4.  Verify **Test Case 6** (Tracking).
5.  Logout and Login as Admin (`07700000000` / `adminpassword`) for **Test Case 7**.
6.  Update order status.
7.  Relogin as User to confirm status change.

4.3 Expected Results

*   All pages load without 404/500 errors.
*   Forms validate inputs correctly (e.g., required fields).
*   Calculations (Price * Amount) are accurate.
*   Map functions smoothly.

4.4 Actual Results

*   [To be filled during execution. Example: "Passed - All flows worked as expected."]

4.5 Pass/Fail Criteria

*   **Pass:** Critical paths (Signup -> Order -> Checkout) function without crashing. Data is saved correctly.
*   **Fail:** Server errors (500), broken links, incorrect cost calculations, or inability to complete an order.

5. Defect Management

5.1 Logging Defects

Defects should be logged in the project issue tracker (e.g., GitHub Issues, Jira) with:
*   Defect ID
*   Description
*   Steps to Reproduce
*   Severity/Priority
*   Screenshot/Logs

5.2 Defect Life Cycle

1.  **New:** Defect reported.
2.  **Assigned:** Developer assigned to fix.
3.  **Fixed:** Developer commits fix.
4.  **Verified:** Tester confirms fix works.
5.  **Closed:** Defect resolved.

5.3 Severity and Priority

*   **Critical:** System crash or data loss (Immediate fix).
*   **High:** Major functionality broken (Fix before release).
*   **Medium:** Minor functional issue or UI glitch (Fix in next sprint).
*   **Low:** Cosmetic issue or suggestion (Fix when time permits).

6. Test Sign-off

6.1 Criteria for Test Sign-off

*   All "Critical" and "High" priority test cases passed.
*   Zero open "Critical" defects.
*   Code freeze implemented.

6.2 Test Summary Report

*   Total Test Cases: 7
*   Passed: [Number]
*   Failed: [Number]
*   Blocking Defects: [Number]
*   Recommendation: [Proceed/Do Not Proceed]

7. Appendix

7.1 Glossary

*   **Django:** High-level Python web framework.
*   **Tailwind:** Utility-first CSS framework.
*   **Leaflet:** JavaScript library for interactive maps.

7.2 Acronyms

*   **UI:** User Interface
*   **UX:** User Experience
*   **KW:** Kilowatt (Electricity unit)

7.3 References

*   Project Requirements Document (PRD)
*   Django Documentation
*   OpenStreetMap Usage Policy

