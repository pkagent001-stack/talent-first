# Talent First CRM Schema

## Overview

This document defines the complete data model and entity relationships for the Talent First recruitment CRM system.

---

## Core Entities

### 1. Candidate

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `first_name` | String(100) | Yes | Candidate first name |
| `last_name` | String(100) | Yes | Candidate last name |
| `email` | String(255) | Yes | Primary email address |
| `phone` | String(50) | No | Primary phone number |
| `linkedin_url` | String(500) | No | LinkedIn profile URL |
| `current_title` | String(200) | No | Current job title |
| `current_company` | String(200) | No | Current employer |
| `location` | String(300) | No | City, State, Country |
| `experience_years` | Integer | No | Total years of experience |
| `salary_current` | Decimal | No | Current annual salary |
| `salary_expected` | Decimal | No | Expected annual salary |
| `skills` | JSON Array | No | Array of skill tags |
| `source` | String(100) | No | Recruitment source channel |
| `created_at` | DateTime | Yes | Record creation timestamp |
| `updated_at` | DateTime | Yes | Last modification timestamp |
| `status` | Enum | Yes | Current pipeline status |

### 2. Application

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `candidate_id` | UUID | Yes | FK to Candidate |
| `job_id` | UUID | Yes | FK to Job |
| `stage` | Enum | Yes | Current interview stage |
| `stage_history` | JSON | No | Array of stage transitions |
| `applied_at` | DateTime | Yes | Application submission date |
| `last_activity` | DateTime | No | Last interaction timestamp |
| `rating` | Integer | No | 1-5 candidate rating |
| `notes` | Text | No | Internal recruiter notes |
| `assigned_recruiter_id` | UUID | Yes | FK to Recruiter |
| `rejection_reason` | String(500) | No | Reason if rejected |

### 3. Job

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `title` | String(200) | Yes | Job title |
| `department` | String(100) | Yes | Department name |
| `location` | String(300) | Yes | Job location |
| `type` | Enum | Yes | full-time/part-time/contract |
| `remote_policy` | Enum | Yes | on-site/hybrid/remote |
| `salary_min` | Decimal | No | Minimum salary range |
| `salary_max` | Decimal | No | Maximum salary range |
| `description` | Text | Yes | Full job description |
| `requirements` | JSON Array | Yes | Array of requirements |
| `benefits` | JSON Array | No | Array of benefits |
| `hiring_manager_id` | UUID | Yes | FK to Hiring Manager |
| `assigned_recruiter_id` | UUID | Yes | FK to Recruiter |
| `status` | Enum | Yes | open/paused/closed/filled |
| `priority` | Enum | No | low/medium/high/urgent |
| `created_at` | DateTime | Yes | Job creation timestamp |
| `filled_at` | DateTime | No | Date position was filled |

### 4. Company (Client)

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `name` | String(200) | Yes | Company legal name |
| `industry` | String(100) | No | Industry classification |
| `website` | String(255) | No | Company website URL |
| `size` | Enum | No | startup/small/medium/enterprise |
| `linkedin_url` | String(500) | No | Company LinkedIn page |
| `address` | Text | No | Headquarters address |
| `primary_contact_name` | String(200) | No | Primary contact person |
| `primary_contact_email` | String(255) | No | Primary contact email |
| `primary_contact_phone` | String(50) | No | Primary contact phone |
| `notes` | Text | No | Internal notes about client |
| `created_at` | DateTime | Yes | Record creation timestamp |

### 5. Recruiter (User)

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `first_name` | String(100) | Yes | First name |
| `last_name` | String(100) | Yes | Last name |
| `email` | String(255) | Yes | Email address |
| `phone` | String(50) | No | Phone number |
| `role` | Enum | Yes | admin/recruiter/sourcer |
| `team` | String(100) | No | Team or division |
| `avatar_url` | String(500) | No | Profile photo URL |
| `is_active` | Boolean | Yes | Account active status |
| `created_at` | DateTime | Yes | Account creation date |

### 6. Activity

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | UUID | Yes | Unique identifier |
| `type` | Enum | Yes | call/email/meeting/note/interview/offer |
| `candidate_id` | UUID | No | FK to Candidate |
| `application_id` | UUID | No | FK to Application |
| `job_id` | UUID | No | FK to Job |
| `user_id` | UUID | Yes | FK to Recruiter (who performed) |
| `subject` | String(300) | No | Activity subject |
| `description` | Text | No | Activity details |
| `scheduled_at` | DateTime | No | Scheduled time (for calls/meetings) |
| `completed_at` | DateTime | No | Actual completion time |
| `outcome` | String(100) | No | Outcome of the activity |
| `created_at` | DateTime | Yes | Record creation timestamp |

---

## Enumerations

### Candidate Status
```
- new
- screening
- in_progress
- interview_scheduled
- offer_stage
- hired
- rejected
- withdrawn
- inactive
```

### Application Stage
```
- applied
- screening
- phone_screen
- technical_interview
- panel_interview
- final_interview
- reference_check
- offer
- hired
- rejected
```

### Job Status
```
- draft
- open
- paused
- closed
- filled
- cancelled
```

### Activity Type
```
- call
- email_sent
- email_received
- meeting
- interview
- note
- offer_extended
- offer_accepted
- offer_declined
```

---

## Relationships

```
Company (1) ──── (*) Job
    │                  │
    │                  │
    │                  │
    └─── (*) Candidate │───── (*) Application ────── (1) Job
         │                      │
         │                      │
         │                      ├─── (1) Recruiter
         │                      │
         │                      └─── (*) Activity
         │
         └─── (*) Activity

Recruiter (1) ──── (*) Activity
        │
        └─── (*) Application
```

---

## Indexes

### Primary Indexes
- `candidate.id` (B-tree)
- `application.id` (B-tree)
- `job.id` (B-tree)

### Secondary Indexes
- `candidate.email` (Unique B-tree)
- `application.candidate_id` (B-tree)
- `application.job_id` (B-tree)
- `activity.candidate_id` (B-tree)
- `activity.user_id` (B-tree)
- `job.status` (B-tree)
- `job.assigned_recruiter_id` (B-tree)

---

## Audit Fields

All entities include:
- `created_at` — Record creation timestamp
- `updated_at` — Last modification timestamp

---

## Data Retention

- Inactive candidates: Archive after 24 months of no activity
- Activities: Retain for 7 years
- Deleted records: Soft delete with `deleted_at` timestamp

---

*Last Updated: 2026-05-10*
*Version: 1.0*