
# Signup Automation Script (Playwright + Python)

In this project, automates and end-to-end multi step used for signup flow Playwright(PYTHON).
It covers from Automation, OTP verification via Gmail, dropdown handling to random selection of data and file uploads.

## Environment Setup:
- Language : Python 3.14.2
- Automation Framework: Playwright
- Browser used: Chromium

## Prerequisites:
Before Start the Script:
- Check Python version(3.14.2)
- Check pip package manager available
- Playwright installed
- Internet connection enabled
- Gmail account access for OTP reading

## Setup instrucations:

### Step 1: Create Project Folder
- Create a Folder on Desktop
    - QA

### Step 2: Add Script file
- signup_automation_script.py
- gmail_otp_reader.py

### Step 3: Install Dependencies:
- install Playwright
    - pip install playwright
- facing issue while install playwright then, i use
    - python -m pip install playwright

### Step 4: (Option Manual Browser install notes)
- python -m playwright install chromium@1223
- python -m playwright install chromium-headless-shell@1223
- python -m playwright install firefox@1522
- python -m playwright install webkit@2287
- python -m playwright install ffmpeg@1011
- python -m playwright install winldd@1007

### Step 4: How to Run
- python signup_automation_script.py

📁 Project Structure

QA/
├── signup_automation_script.py
├── gmail_otp_reader.py
├── creadentails.json
├── token.json
├── 1.jpg
├── 2.jpg
├── 3.jpg
├── 4.pdf
├── 5.csv
├── Test_Reports(Folder)
└── READ_execution_steps.md
 
## Features 
- Automated signup flow (multi-step form)
- Dynamic email generation (prevents duplicate signup issues)
- Dynamic phone number generation
- OTP fetching from Gmail
- Smart dropdown handling
- Random selections
- File upload automation
- Step-by-step test execution logs with real-time terminal output 
(shows which fields are being filled and current progress like step 1/2/3...)
- Automatic screenshot capture for every step and storage in `Test_Reports` folder
- Detailed execution tracking displayed in terminal (logs every input value and action performed)


## Automation Flow

### 1. Initial Setup:
- Launches browser (non-headless mode)
- Opens signup page (https://authorized-partner.vercel.app/)

### 2. User Registration:
- Clicks "Get Started"
- Accepts Terms & Conditions
- Fills personal details:
    - First name
    - Last name
    - Dynamic email
    - Dynamic phone number
    - Password

### 3. OTP Verification
- Waits for OTP screen
- Fetches OTP from Gmail using:
    - get_latest_otp_from_gmail()
- Auto-fills OTP fields
- Verifies account

### 4. Agency Details:
- Agency name
- Role
- Email
- Address
- Region selection (Nepal dropdown handling)

### 5. Experience & Services
- Selects random experience level
- Enters:
    - Students handled
    - Focus area
    - Success metrics
- Randomly selects services
    - Career Counseling
    - Admission Applications
    - Visa Processing
    - Test Prepration

### 6. Business Preferences
- Registration number (random)
- Preferred country selection
- Institution type selection:
    - Universities / Colleges / Vocational School / Other
- Certification selection

### 7. File Upload:
- Randomly uploads 2 files

## Test Data Used
- Email (Dynamic)
    - To avoid duplicate registration:
        - surithakur2k22+timestamp@gmail.com

- Phone Number (Dynamic)
    - Generated using timestamp:
        - 9845XXXXXX

- OTP Source:
    - OTP is fetched automatically from Gmail inbox
    - Handled via:
        - gmail_otp_reader.py

## Troubleshooting:

1. Playwright instal issue
    - python -m playwright install
2. Browser issues
    - python -m playwright install chromium
3. OTP not received:
- Check:
    - Gmail configuration
    - gmail_otp_reader.py setup
    - Internet connectivity