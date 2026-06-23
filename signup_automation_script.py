import time
import random
import string
import os
from playwright.sync_api import sync_playwright
from gmail_otp_reader import get_latest_otp_from_gmail


def select_random_dropdown_option(page, dropdown_trigger_locator, options_list=None):
    try:
        dropdown_trigger_locator.scroll_into_view_if_needed()
        dropdown_trigger_locator.click(force=True)
        page.wait_for_timeout(1000)

        if options_list:
            chosen_option = random.choice(options_list)
            print(f"[Dropdown] Selecting Random Option: {chosen_option}")
                        
            page.keyboard.type(chosen_option)
            page.wait_for_timeout(1200) 
            option_selector = page.locator(f'div[role="option"]:has-text("{chosen_option}")').or_(page.locator(f'text={chosen_option}')).last
            option_selector.click(force=True)
        else:
            print("[Dropdown] Interacting with dropdown via arrow keys...")
            for _ in range(random.randint(1, 3)):
                page.keyboard.press("ArrowDown")
                page.wait_for_timeout(150)
            page.keyboard.press("Enter")
            
        page.wait_for_timeout(1000)
        return True
    except Exception as e:
        print(f"Dropdown handle fail: {e}")
        page.keyboard.press("Escape")
        return False

def click_visible(locator):
    count = locator.count()
    for i in range(count):
        el = locator.nth(i)
        try:
            if el.is_visible():
                el.click()
                return
        except:
            pass
    raise Exception("No visible element found for locator")

def signup_automation_script():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Target Setup for Screenshot Directory
        current_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in locals() else os.getcwd()
        screenshot_dir = os.path.join(current_dir, "Test_Report")
        os.makedirs(screenshot_dir, exist_ok=True)

        print("\n Starting Automation Script...")
        page.goto("https://authorized-partner.vercel.app/", wait_until="networkidle")

        # Get Started

        print("Clicking 'Get Started'...")
        click_visible(page.get_by_role("button", name="Get Started"))

        print("Checking Terms & Conditions and Privacy Policy...")
        page.get_by_label("I agree to the Terms of Service and Privacy Policy").check()
        click_visible(page.get_by_role("button", name="Continue"))

        # STEP 1: Personal Details
       
        print("\n STEP 1: Personal Details ---")
        print("Total fields to fill in Step 1: 5 (First Name, Last Name, Email Address, Phone Number, Password)")
        step1_filled = 0
        
        try:
            first_name = "Sulindra Kumar"
            page.get_by_placeholder("Enter Your First Name").fill(first_name)
            print(f"[1/5] First Name: {first_name}")
            step1_filled += 1

            last_name = "Thakur"
            page.get_by_placeholder("Enter Your Last Name").fill(last_name)
            print(f"[2/5] Last Name: {last_name}")
            step1_filled += 1

            dynamic_email = f"surithakur2k22+{int(time.time())}@gmail.com"
            page.locator('input[type="email"]').first.fill(dynamic_email)
            print(f"[3/5] Email Address: {dynamic_email}")
            step1_filled += 1

            phone = f"9845{str(int(time.time()))[-6:]}"
            page.get_by_placeholder("00-00000000").fill(phone)
            print(f"[4/5] Phone Number: {phone}")
            step1_filled += 1

            password = "Test@12345"
            page.locator('input[type="password"]').nth(0).fill(password)
            page.locator('input[type="password"]').nth(1).fill(password)
            print(f"[5/5] Password filled: {password}")
            step1_filled += 1
        except Exception as e:
            print(f"Error during filling Step 1: {e}")

        if step1_filled == 5:
            print(f"STEP 1 RESULT: Pass ({step1_filled}/5 fields completed successfully)")
        else:
            print(f"STEP 1 RESULT: Fail ({step1_filled}/5 fields completed)")

        page.screenshot(path=os.path.join(screenshot_dir, "step1_personal_details.png"))
        click_visible(page.get_by_role("button", name="Next"))

        # STEP 2: OTP Verification

        print("\n STEP 2: OTP Verification ---")
        print("Waiting for OTP screen...")
        page.wait_for_selector("text=Email Verification code", timeout=20000)

        print("Fetching OTP from Gmail...")
        otp = get_latest_otp_from_gmail(target_email=dynamic_email)
        print(f"OTP Received: {otp}")

        if len(otp) != 6:
            raise Exception(f"Expected 6-digit OTP, got: {otp}")

        page.wait_for_timeout(1500)
        otp_inputs = page.locator('input[maxlength="1"]:visible')
        count = otp_inputs.count()
        step2_passed = False

        if count >= 6:
            print(f"Entering 6-digit OTP box by box...")
            for i, digit in enumerate(otp[:6]):
                otp_inputs.nth(i).click()
                otp_inputs.nth(i).fill(digit)
            step2_passed = True
        else:
            print("Entering OTP in single text field...")
            single_otp_input = page.locator('input[type="text"]:visible, input[type="tel"]:visible, input[autocomplete="one-time-code"]').first
            if single_otp_input.count() > 0:
                single_otp_input.click()
                single_otp_input.fill(otp)
                step2_passed = True

        if step2_passed:
            print("STEP 2 RESULT: Pass (OTP entered into inputs)")
        else:
            print("STEP 2 RESULT: Fail (Could not fill OTP fields)")

        page.screenshot(path=os.path.join(screenshot_dir, "step2_otp_entered.png"))
        click_visible(page.get_by_role("button", name="Verify Code"))
        
        page.wait_for_selector("text=About your Agency", timeout=30000)
        print("OTP Verified and Authenticated Successfully!")

        # STEP 3: Agency Details
        
        print("\n STEP 3: Agency Details ---")
        print("Total fields to fill in Step 3: 6 (Name, Role of Agency, Email Address, Website, Address, Region of Operation)")
        step3a_filled = 0

        try:
            agency_name_val = "sulindra kumar thakur"
            agency_name = page.get_by_placeholder("Enter Agency Name").or_(page.locator('input[type="text"]').first)
            agency_name.wait_for(state="visible", timeout=10000)
            agency_name.fill(agency_name_val)
            print(f"[1/6] Name: {agency_name_val}")
            step3a_filled += 1
            page.wait_for_timeout(500)

            role_val = "Employee"
            agency_role = page.get_by_placeholder("Enter Your Role in Agency").or_(page.locator('input').nth(1))
            agency_role.fill(role_val)
            print(f"[2/6] Role of Agency: {role_val}")
            step3a_filled += 1
            page.wait_for_timeout(500)
            
            agency_email_val = "sulindrathakur@gmail.com"
            agency_email = page.locator('input[type="email"]').last
            agency_email.fill(agency_email_val)
            print(f"[3/6] Email Address: {agency_email_val}")
            step3a_filled += 1
            page.wait_for_timeout(500)

            website_val = "www.sulindrathakur.com"
            agency_web = page.get_by_placeholder("Enter Your Agency Website").or_(page.locator('input').nth(3))
            agency_web.fill(website_val)
            print(f"[4/6] Website: {website_val}")
            step3a_filled += 1
            page.wait_for_timeout(500)
            
            address_val = "kathmandu"
            agency_address = page.get_by_placeholder("Enter Your Agency Address").or_(page.locator('input').nth(4))
            agency_address.fill(address_val)
            print(f"[5/6] Address: {address_val}")
            step3a_filled += 1
            page.wait_for_timeout(500)

            print("Opening Region of Operation Dropdown...")
            dropdown_trigger = page.locator('div[role="combobox"]').or_(page.locator('text=Select Your Region of Operation')).first
            dropdown_trigger.click(force=True)
            page.wait_for_timeout(1000)

            nepal_selection = page.locator('text="Nepal"').or_(page.locator('div[role="option"]:has-text("Nepal")')).first
            try:
                nepal_selection.click(timeout=4000)
            except:
                page.keyboard.type("Nepal")
                page.keyboard.press("Enter")
            print("[6/6] Region of Operation: Nepal")
            step3a_filled += 1
        except Exception as e:
            print(f"Error during filling Step 3(A): {e}")

        if step3a_filled == 6:
            print(f"STEP 3 RESULT: Pass ({step3a_filled}/6 fields completed)")
        else:
            print(f"STEP 3 RESULT: Fail ({step3a_filled}/6 fields completed)")

        page.screenshot(path=os.path.join(screenshot_dir, "step3_agency_details.png"))
        next_btn = page.locator('button:has-text("Next")').last
        next_btn.click(force=True)
        
        # STEP 4: Professional Experience 
        
        print("\n STEP 4: Experience & Metrics ---")
        print("Total fields to fill in Step 4: 5 (Year of Experience, Number of Students Recruitted Annually, Focus Area, success Metrics, Services Provided)")
        step3b_filled = 0

        page.wait_for_selector("text=Experience and Performance Metrics", state="visible", timeout=20000)
        page.wait_for_timeout(1000) 

        try:
            exp_dropdown = page.get_by_text("Select Your Experience Level").or_(page.locator('div:has-text("Years of Experience") + div')).first
            if select_random_dropdown_option(page, exp_dropdown):
                print("[1/5] Year of Experience")
                step3b_filled += 1
            
            page.evaluate("window.scrollTo(0, 0);")
            page.wait_for_timeout(500)

            students_val = "50"
            students_input = page.get_by_placeholder("Enter an approximate number.")
            students_input.fill(students_val)
            print(f"[2/5] Number of Students Recruited Annually: {students_val}")
            step3b_filled += 1

            focus_val = "Undergraduate admissions"
            focus_input = page.get_by_placeholder("E.g., Undergraduate admissions to Canada.")
            focus_input.fill(focus_val)
            print(f"[3/5] Focus Area: {focus_val}")
            step3b_filled += 1

            metrics_val = "95"
            metrics_input = page.get_by_placeholder("E.g., 90%")
            metrics_input.fill(metrics_val)
            print(f"[4/5] Success Metrics: {metrics_val}%")
            step3b_filled += 1

            services = ["Career Counseling", "Admission Applications", "Visa Processing", "Test Prepration"]
            selected_services = random.sample(services, k=random.randint(1, min(3, len(services))))
            for service in selected_services:
                try:
                    page.locator(f'text={service}').first.click()
                    page.wait_for_timeout(200)
                except:
                    pass
            print(f"[5/5] Services Provided: {', '.join(selected_services)}")
            step3b_filled += 1
        except Exception as e:
            print(f"Error during filling Step 3(B): {e}")

        if step3b_filled == 5:
            print(f"STEP 4 RESULT: Pass ({step3b_filled}/5 fields completed)")
        else:
            print(f"STEP 4 RESULT: Fail ({step3b_filled}/5 fields completed)")

        page.screenshot(path=os.path.join(screenshot_dir, "step3_professional_experience.png"))
        step3_next_btn = page.locator('button:has-text("Next")').last
        step3_next_btn.wait_for(state="visible", timeout=10000)
        step3_next_btn.scroll_into_view_if_needed()
        page.wait_for_function(
            """() => {
                const btns = Array.from(document.querySelectorAll('button'));
                return btns.some(b => b.innerText.includes('Next') && !b.disabled);
            }"""
        )
        step3_next_btn.click()

        # STEP 5: Business Verification & Uploads
        
        print("\n STEP 5: Verification & Business Details ---")
        print("Total fields to fill in Step 4: 5 (Business Registration Number, Preferred Country, Preferred Institution Type, Certification Details, File Uploads)")
        step4_filled = 0

        page.wait_for_selector("text=Provide Business Details and Set Preferences", state="visible", timeout=20000)
        page.wait_for_timeout(1000)

        try:
            random_reg_num = "".join(random.choices(string.digits, k=10))
            reg_input = page.get_by_placeholder("Enter your registration number")
            reg_input.fill(random_reg_num)
            print(f"[1/5] Business Registration Number: {random_reg_num}")
            step4_filled += 1

            country_dropdown = page.get_by_text("Select Your Preferred Countries").or_(
                page.locator('div:has-text("Preferred Countries") + div')
            ).first
            country_dropdown.click(force=True)
            page.wait_for_timeout(500)

            nepal_option = page.locator('text="Nepal"').or_(page.locator('div[role="option"]:has-text("Nepal")')).first
            try:
                nepal_option.click(timeout=4000)
            except:
                page.keyboard.type("Nepal")
                page.keyboard.press("Enter")
            print("[2/5] Preferred Country: Nepal")
            step4_filled += 1
            
            page.evaluate("window.scrollTo(0, 0);")
            reg_input.click(force=True)

            institution_options = ["Universities", "Colleges", "Vocational School", "Other"]
            chosen_institution = random.choice(institution_options)
            page.locator(f'text={chosen_institution}').or_(page.get_by_label(chosen_institution)).first.click()
            print(f"[3/5] Preferred Institution Type: {chosen_institution}")
            step4_filled += 1

            certifications = ["ICEF Certified Education Agent", "British Council Certified Agent", "QEAC Qualified Education Agent Counsellor"]
            selected_certification = random.choice(certifications)
            cert_input = page.get_by_placeholder("E.g., ICEF Certified Education Agent")
            cert_input.fill(selected_certification)
            print(f"[4/5] Certification Details(Optional): {selected_certification}")
            step4_filled += 1

            # File Upload Section
            qa_folder_path = os.path.join(current_dir, "Upload_file")
            all_possible_files = []
            if os.path.exists(qa_folder_path):
                all_files_in_qa = os.listdir(qa_folder_path)
                all_possible_files = [os.path.join(qa_folder_path, f) for f in all_files_in_qa if os.path.isfile(os.path.join(qa_folder_path, f))]

            if not all_possible_files:
                os.makedirs(qa_folder_path, exist_ok=True)
                fallback_names = ["1.png", "2.png"]
                for name in fallback_names:
                    p_file = os.path.join(qa_folder_path, name)
                    with open(p_file, "w") as f: f.write("Dummy content for testing")
                    all_possible_files.append(p_file)

            selected_files = random.sample(all_possible_files, 2)
            file_inputs = page.locator('input[type="file"]')
            
            file_inputs.nth(0).set_input_files(selected_files[0])
            page.wait_for_timeout(1000)
            file_inputs.nth(1).set_input_files(selected_files[1])
            page.wait_for_timeout(1000)
            print(f"[5/5] Documents uploaded: {os.path.basename(selected_files[0])}, {os.path.basename(selected_files[1])}")
            step4_filled += 1
        except Exception as e:
            print(f"Error during filling Step 4: {e}")

        if step4_filled == 5:
            print(f"STEP 5 RESULT: Pass ({step4_filled}/5 fields completed)")
        else:
            print(f"STEP 5 RESULT: Fail ({step4_filled}/5 fields completed)")

        page.screenshot(path=os.path.join(screenshot_dir, "step4_final_submission.png"))
        print("\n Flow Completed! Script paused for you to check details. ---")
        context.close()
        browser.close()


if __name__ == "__main__":
    signup_automation_script()