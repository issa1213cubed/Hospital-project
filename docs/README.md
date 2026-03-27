# Supporting Documentation

## Wireframes
Wireframes design discussion: 
Before we created our low-fidelity wireframes we researched existing patient portals such as the NHS App and some private healthcare booking systems. We had to draw inspiration from clean layouts, prominent call-to-action buttons and a straightforward easy to follow navigations. All of which are essential for our users for example the user persona Skyla (busy professional and Peter (retired, less tech-savvy).
Our wireframes focus on the core user journeys identified in our user stories:
- Home page: Provides quick links to login, register and view doctors
- Registration/Login: simple forms with clear labels and error prevention hints
- Doctor listing: display doctors with specialties and availability status; users can click to book
- Appointment booking: a step-by-step form that shows availability and confirms booking
- Patient dashboard: after login, patients can see their upcoming appointments and a link to medical records

Navigation needs to be consistent across a side bar ensuring users never feel lost. We also paid attention to accessibility by using large and legible fonts and high contrast colour schemes. 

### Patient Login
![The Login Page](The%20Login%20Page.png)
### Patient Home Page
![The Patient Home Page](The%20Patient%20Home%20Page%20.png)
### Patient - Booking Doctors
![Patient Doctor Booking](Patient%20Docter%20Booking.png)
### Patient Booking Appointment Page
![The Patient Booking Page](The%20Patient%20Booking%20Page%20.png)

For the Doctor Side, Information needed to be readily available and easily accessible. This is to ensure that no detail is gone amiss and so that patient Data remains secure.

### Doctor Login
![Doctor Login](Doctor%20Login.png)
### Doctor Homepage
![Doctor Homepage](Doctor%20Homepage.png)
### Doctor Patient List
![Doctor Patient List](Doctor%20Patient%20List.png)
### Doctor - Patient Data
![Patient Data For Doctor](Patient%20Data%20For%20Doctor.png)


## Diagrams

### ERD

![Entity Relationship Diagram](Entity%20Relationship%20Diagram%20(ERD).png) 

### UML Use Case Diagram

![UML Use Case Diagram](UML%20Use%20Case%20Diagram%20.png)

### User Journeys

Here is where I will show the user journeys for the intended users. As we can tell from both the product specifications and user stories, the hospital booking service will require two separate user journeys. One for the patients who intend to use the booking service to select and book available doctors for appointments. And doctors who will need to be able showcase their availability and view the medical records of the patients that have booked them. To visualise the user journey, I used flowcharts.

![Patient User Journey](Patient-User-Journey.png)

Here is a user journey for the doctors:

![Doctor User Journey](Doctor-User-Journey.png)

## Burndown Charts
### Sprint 1 Burndown Chart 

![Sprint 1 Burndown](Sprint%201%20burndown%20chart.png)

Sprint 1 ran from 23rd February to 2nd March with a total of 15 story 
points across four tasks: 

- user registration with form validation
- secure login page with session management
- doctor listing page using mock data
- basic navigation system

The chart shows a consistent and steady burndown across the sprint, reflecting the team's effective 
daily stand-ups and collaborative use of GitHub to track and complete 
each task on schedule.

### Sprint 2 Burndown Chart

![Sprint 2 Burndown](Sprint%202%20Burndown%20chart%20.png)

Sprint 2 ran from 2nd March to 14th March with 13 story points covering 
the appointment booking system, real-time doctor availability calendar, 
and session management hardening. The slight plateau visible between 
7th-9th March reflects the additional complexity encountered when 
resolving the double booking vulnerability, which was identified and 
fixed during this sprint using a centralised locking system.

### Sprint 3 Burndown Chart

![Sprint 3 Burndown](Sprint%203%20Burndown%20chart.png)

Sprint 3 ran from 23rd March to 28th March with 6 story points covering 
the medical records portal with role-based access control, final UI 
polish across all pages, and end-to-end system testing. The smooth and 
consistent burndown reflects the team's improved workflow, with all 
tasks completed two days ahead of the 30th March submission deadline.

## Persona Profiles
![Persona Profiles](persona-profiles.png)

## User Story Mapping
![User Story Mapping](User%20story%20mapping%20diagram.png)

## Product Specification

| Sector | Detail |
|---|---|
| Product Name | Self Service Patient-Centric Hospital System |
| Problem to Solve | Seamless access to medical records and treatments |
| Target Users | Universal, from age 13 onwards |
| Product Goal | Allow UX to be more concise and clearer for patients to navigate |
| Scope | Dynamic booking reminders for appointments |
| Out of Scope | Weak authentication with patient medical records |
| Key Features | View calendar, book appointments, view patient portals |
| Tech Stack | Backend: Flask (Python), Frontend: HTML/CSS/JavaScript, Database: SQLite, Version Control: Git/GitHub |
| Success Metric | User testing after every sprint and maintenance checks |
| Constraints | Built in 8 weeks with 2 developers |

## Risk Registers

### Sprint 1 Risk Register

| ID | Risk | Likelihood | Consequence | Owner | Contingent Action |
|---|---|---|---|---|---|
| 1 | Vulnerability in security on the website | Low | Very High | Development Team | Review and evaluate with a secured backup |
| 2 | Layout of creation was misconstrued | Low | High | Development Team | Review requirements with stakeholder |

### Sprint 2 Risk Register

| ID | Risk | Likelihood | Consequence | Owner | Contingent Action |
|---|---|---|---|---|---|
| 1 | Double booking if synchronisation is not updated quickly | Low | Very High | Development Team | Update time release for more accurate synchronisation |
| 2 | Unsecured session management leading to data breach | Low | Very High | Development Team | Use regenerative session IDs |

### Sprint 3 Risk Register

| ID | Risk | Likelihood | Consequence | Owner | Contingent Action |
|---|---|---|---|---|---|
| 1 | Patient medical records expose incorrect data | Low | Very High | Development Team | RBAC implemented on API level |
| 2 | Incomplete test coverage at submission | Medium | High | Whole Team | Formal test plan covering 90%+ of user flows |
| 3 | UI inconsistency across browsers | Medium | Medium | Development Team | Manual cross-browser testing before submission |
| 4 | GitHub repository not accessible to markers | Low | High | Scrum Master | Verify repository is public before submission |
| 5 | Missing documentation sections at deadline | Low | High | Product Owner | Complete all placeholders before 30th March |
