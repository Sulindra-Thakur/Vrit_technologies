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
            print(f"Selecting Random Option: {chosen_option}")
                        
            page.keyboard.type(chosen_option)
            page.wait_for_timeout(1200) 
            option_selector = page.locator(f'div[role="option"]:has-text("{chosen_option}")').or_(page.locator(f'text={chosen_option}')).last
            option_selector.click(force=True)
        else:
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

        page.goto("https://authorized-partner.vercel.app/", wait_until="networkidle")

        # Get Started
        print("Clicking Get Started...")
        click_visible(page.get_by_role("button", name="Get Started"))

        page.get_by_label("I agree to the Terms of Service and Privacy Policy").check()
        click_visible(page.get_by_role("button", name="Continue"))

        # step 1: Personal Details

        page.get_by_placeholder("Enter Your First Name").fill("Sulindra Kumar")
        page.get_by_placeholder("Enter Your Last Name").fill("Thakur")

        # static Gmail (same inbox should receive OTP)
        # email = "surithakur2k22@gmail.com"
        # here we use dynamic email because of surithakur2k22@gmail.com already register in this website and if we 
        # again use same email then it show this email already register so to prevent that message we use dynamic email to get otp 
        # in same email
        dynamic_email = f"surithakur2k22+{int(time.time())}@gmail.com"
        page.locator('input[type="email"]').first.fill(dynamic_email)

        # here also we use dynamic phone number
        phone = f"9845{str(int(time.time()))[-6:]}"
        page.get_by_placeholder("00-00000000").fill(phone)

        # password
        page.locator('input[type="password"]').nth(0).fill("Test@12345")
        page.locator('input[type="password"]').nth(1).fill("Test@12345")

        click_visible(page.get_by_role("button", name="Next"))

        
        # step 2: Otp verification
       
        print("Waiting for OTP screen...")
        page.wait_for_selector("text=Email Verification code", timeout=20000)

        print("Fetching OTP from Gmail...")
        otp = get_latest_otp_from_gmail(target_email=dynamic_email)
        print("OTP Received:", otp)

        if len(otp) != 6:
            raise Exception(f"Expected 6-digit OTP, got: {otp}")

        page.wait_for_timeout(1500)

        otp_inputs = page.locator('input[maxlength="1"]:visible')
        count = otp_inputs.count()

        if count >= 6:
            print(f"Filling {count} separate OTP boxes...")
            for i, digit in enumerate(otp[:6]):
                otp_inputs.nth(i).click()
                otp_inputs.nth(i).fill(digit)
        else:
            print("Separate boxes not found. Attempting single-input text field fill...")
            # Strategy 2: If only 1 input is found, fill the whole 6-digit string into it
            single_otp_input = page.locator('input[type="text"]:visible, input[type="tel"]:visible, input[autocomplete="one-time-code"]').first
            
            if single_otp_input.count() > 0:
                single_otp_input.click()
                single_otp_input.fill(otp)
            else:
                raise Exception("Could not find any suitable OTP input element.")

        click_visible(page.get_by_role("button", name="Verify Code"))
        
        page.wait_for_selector("text=About your Agency", timeout=30000)
        print("OTP Verified Successfully!")

        
        # Step 3: Agency Details
       
        agency_name = page.get_by_placeholder("Enter Agency Name").or_(page.locator('input[type="text"]').first)
        agency_name.wait_for(state="visible", timeout=10000)
        agency_name.fill("sulindra kumar thakur")
        page.wait_for_timeout(1000)

        agency_role = page.get_by_placeholder("Enter Your Role in Agency").or_(page.locator('input').nth(1))
        agency_role.fill("Employee")
        page.wait_for_timeout(1000)
        
        agency_email = page.locator('input[type="email"]').last
        agency_email.fill("sulindrathakur@gmail.com")
        page.wait_for_timeout(1000)

        agency_web = page.get_by_placeholder("Enter Your Agency Website").or_(page.locator('input').nth(3))
        agency_web.fill("www.sulindrathakur.com")
        page.wait_for_timeout(1000)
        
        agency_address = page.get_by_placeholder("Enter Your Agency Address").or_(page.locator('input').nth(4))
        agency_address.fill("kathmandu")
        page.wait_for_timeout(1000)

        print("Opening Region of Operation Dropdown...")
        dropdown_trigger = page.locator('div[role="combobox"]').or_(page.locator('text=Select Your Region of Operation')).first
        dropdown_trigger.click(force=True)
        page.wait_for_timeout(1500)

        print("Selecting 'Nepal'...")
        nepal_selection = page.locator('text="Nepal"').or_(page.locator('div[role="option"]:has-text("Nepal")')).first
        try:
            nepal_selection.click(timeout=4000)
        except:
            page.keyboard.type("Nepal")
            page.keyboard.press("Enter")
            
        print("Region 'Nepal' selected successfully!")
        page.wait_for_timeout(2000)

        # Click on Next button
        print("Clicking 'Next' button for Step 3...")
        next_btn = page.locator('button:has-text("Next")').last
        next_btn.click(force=True)
        
        # Step 3: Years of Experience
        page.wait_for_selector("text=Experience and Performance Metrics", state="visible", timeout=20000)
        page.wait_for_timeout(1500) 

        exp_dropdown = page.get_by_text("Select Your Experience Level").or_(page.locator('div:has-text("Years of Experience") + div')).first
        select_random_dropdown_option(page, exp_dropdown)
        page.wait_for_timeout(1000)
        
        page.evaluate("window.scrollTo(0, 0);")
        page.wait_for_timeout(500)

        students_input = page.get_by_placeholder("Enter an approximate number.")
        students_input.fill("50")

        focus_input = page.get_by_placeholder("E.g., Undergraduate admissions to Canada.")
        focus_input.fill("Undergraduate admissions")

        metrics_input = page.get_by_placeholder("E.g., 90%")
        metrics_input.fill("95")

        services = ["Career Counseling", "Admission Applications", "Visa Processing", "Test Prepration"]
        selected_services = random.sample(services, k=random.randint(1, min(3, len(services))))
        for service in selected_services:
            try:
                page.locator(f'text={service}').first.click()
                page.wait_for_timeout(500)
            except:
                pass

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

        # Step 4: Verification
        page.wait_for_selector("text=Provide Business Details and Set Preferences", state="visible", timeout=20000)
        page.wait_for_timeout(1500)

        random_reg_num = "".join(random.choices(string.digits, k=10))
        reg_input = page.get_by_placeholder("Enter your registration number")
        reg_input.fill(random_reg_num)
        page.wait_for_timeout(1000)

        country_dropdown = page.get_by_text("Select Your Preferred Countries").or_(
        page.locator('div:has-text("Preferred Countries") + div')).first

        country_dropdown.click(force=True)
        page.wait_for_timeout(1000)

        nepal_option = page.locator('text="Nepal"').or_(
        page.locator('div[role="option"]:has-text("Nepal")')
        ).first

        try:
            nepal_option.click(timeout=4000)
        except:
            page.keyboard.type("Nepal")
            page.keyboard.press("Enter")

        print("Nepal selected successfully!")
        page.wait_for_timeout(1000)
        
        page.evaluate("window.scrollTo(0, 0);")
        reg_input.click(force=True)

        institution_options = ["Universities", "Colleges", "Vocational School", "Other"]
        chosen_institution = random.choice(institution_options)
        page.locator(f'text={chosen_institution}').or_(page.get_by_label(chosen_institution)).first.click()
        page.wait_for_timeout(1000)

        certifications = ["ICEF Certified Education Agent", "British Council Certified Agent", "QEAC Qualified Education Agent Counsellor"]
        selected_certification = random.choice(certifications)
        cert_input = page.get_by_placeholder("E.g., ICEF Certified Education Agent")
        cert_input.fill(selected_certification)
        page.wait_for_timeout(1000)

        current_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in locals() else os.getcwd()
        qa_folder_path = os.path.join(current_dir, "QA")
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
        try:
            file_inputs.nth(0).set_input_files(selected_files[0])
            page.wait_for_timeout(2000)
            file_inputs.nth(1).set_input_files(selected_files[1])
            page.wait_for_timeout(2000)
        except Exception as upload_err:
            pass

        print("\nFlow Completed! Script paused for you to check details.")
        context.close()
        browser.close()


if __name__ == "__main__":
    signup_automation_script()
