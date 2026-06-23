# Signup Automation Script (Playwright + Python)
This project is a complete multi-step signup flow automated using Playwright with Python.
It includes end to end signup process like user registration, OTP verification through Gmail, dropdown handling, random data selection, file uploads and capturing screenshots.

This automation reduces manual effort and enables the signup flow to be tested quickly and efficiently.

## Project Overview:-
This automation script covers the entire signup process on the website:
Target URL: https://authorized-partner.vercel.app/

The Script automatically:
- Opens signup page
- Clicks Get Started
- Accepts Term & Conditions
- Fills Personal Details
- Generates dynamic email and phone number
- Fetches OTP from Gmail
- Fills Agency, Professional Experience, Verification Prefernces details
- Handles Dropdown and Random Selection
- Uploads file random
- Captures screenshots at every step
- Print all detailed execution logs in terminal
## Environment Setup:
- Language : Python 3.14.2
- Automation Framework: Playwright
- Browser used: Chromium
- OTP Source: Gmail API / Gmail OTP reader script

## Prerequisites:
Before Start the Script:
- Check Python version(3.14.2)
- Check pip package manager available
- Playwright installed
- Internet connection enabled
- Gmail account access for OTP reading
- Required project file placed inside project folder

## Project Structure:-
Vrit/
├── signup_automation_script.py
├── gmail_otp_reader.py
├── creadentails.json
├── token.json
├── 1.jpg
├── 2.jpg
├── 3.jpg
├── 4.pdf
├── 5.csv
├── Test_Reports/
└── READ_execution_steps.md

## Setup instrucations:

### Step 1: Create Project Folder
- Create a Folder on Desktop
    - Vrit

### Step 2: Add Script file
- signup_automation_script.py
- gmail_otp_reader.py
- creadentails.json
- token.json
And add some files for uploading testing:
- 1.jpg
- 2.jpg
- 3.jpg
- 4.pdf
- 5.csv

### Step 3: Install Dependencies:
install Playwright
- pip install playwright
- if the above command does not work. we use:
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


 
## Features 
- Automated signup flow (multi-step form)
- Dynamic email generation (prevents duplicate signup issues)
- Dynamic phone number generation
- OTP fetching from Gmail
- Smart dropdown handling
- Random selections
- File upload automation
- Automatic screenshot capture for every step and storage in `Test_Reports` folder
- Detailed execution tracking displayed in terminal (logs every input value and action performed)
- Upload_file in last step is also store in Upload_file folder


## Automation Flow

### 1. Initial Setup:
- Launches Chromium browser (non-headless mode)
- Opens signup page (https://authorized-partner.vercel.app/)

### 2. Get Started and Terms Acceptance
- Click Get Started
- check terms of Services and Privacy Policy
- Continue
### 3. Personal Details
- First name
- Last name
- Dynamic email
- Dynamic phone number
- Password
- Confirm Password

### 4. OTP Verification
- Waits for OTP screen
- Fetches OTP from Gmail using:
    - get_latest_otp_from_gmail((target_email = Dynamic_email))
- Auto-fills OTP fields
- Verifies account

### 5. Agency Details:
- Agency name
- Role in Agency
- Email Address
- Address
- Region of Operation

### 6. Professional Experience
- Year of experience
- Number of Student Recruited Annually
- Focus area
- success metrics
- services provided
    
### 6. Business Preferences
- Registration number (random)
- Preferred country selection
- Preferred Institution type
- Certification selection
- File Uploads

### 8. Test_Report:
- Screenshots of each page/step are stored in this folder.(Inside Test_Reports Folder):
    - step1_personal_details.png
    - step2_otp_entered.png
    - step3_agency_details.png
    - step3_professional_experience.png
    - step4_final_submission.png
- This help in debugging and Verify Execution flow.

### 9. Important Function Used in the Script
- Select_random_dropdown_option()
- get_latest_otp_from gmail()

## Test Data Used in Automation
- Email (Dynamic)
    - To avoid duplicate registration:
        - surithakur2k22+timestamp@gmail.com

- Phone Number (Dynamic)
    - To avoid duplicate Phone Number:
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
