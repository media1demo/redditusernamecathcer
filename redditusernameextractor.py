from playwright.sync_api import sync_playwright
import time
import random
import re
from bs4 import BeautifulSoup

def human_delay(min_sec=2, max_sec=5):
    time.sleep(random.uniform(min_sec, max_sec))

def extract_usernames_from_post(url, max_scrolls=12):
    usernames = set()
    
    with sync_playwright() as p:
        # Strong stealth settings
        browser = p.chromium.launch(
            headless=False,  # Set True later, but False helps bypass initially
            args=[
                '--no-sandbox',
                '--disable-blink-features=AutomationControlled',
                '--disable-extensions',
                '--disable-infobars',
                '--start-maximized'
            ]
        )
        
        context = browser.new_context(
            viewport={'width': 1280, 'height': 800},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
            locale='en-US',
            timezone_id='Asia/Kolkata'
        )
        
        # Extra stealth
        context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3]});
            Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']});
        """)
        
        page = context.new_page()
        
        try:
            print(f"🌐 Opening: {url}")
            page.goto(url, wait_until="domcontentloaded")
            human_delay(6, 9)
            
            # Scroll to load comments
            for i in range(max_scrolls):
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                human_delay(3, 5.5)
                print(f"  Scroll {i+1}/{max_scrolls}")
            
            # Get source and parse
            soup = BeautifulSoup(page.content(), 'html.parser')
            
            # Main pattern you showed
            user_links = soup.find_all('a', href=re.compile(r'/user/[^/]+/?$'))
            for link in user_links:
                href = link.get('href')
                if '/user/' in href:
                    username = href.split('/user/')[1].strip('/')
                    if username:
                        usernames.add(username)
            
            # Backup extraction
            for text in soup.find_all(string=re.compile(r'^[A-Za-z0-9_-]{3,25}$')):
                t = text.strip()
                if re.match(r'^[A-Za-z0-9_-]+$', t) and len(t) >= 3:
                    usernames.add(t)
            
            print(f"✅ Extracted {len(usernames)} unique usernames from this post")
            
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            browser.close()
    
    return sorted(list(usernames))

if __name__ == "__main__":
    post_urls = [
"https://www.reddit.com/r/ThirtiesIndia/comments/1p0iccc/saw_this_funny_meme_on_twitter/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1teltfq/read_this_with_an_open_mind/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1r5df09/yes_you_can_lecture_me_saying_this_is_not_ig_but/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ohex6y/bag_kaha_rakhu_guys/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1mv3mbm/took_me_a_long_time_to_understand_this/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ogbpse/had_a_conversation_with_few_college_kids_last/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1mv3mbm/took_me_a_long_time_to_understand_this/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1nd8382/true_or_false/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tiokc4/how_true_is_this_for_you/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1qblor3/on_a_lighter_note_reddit_never_fails_to_amuse_me/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1sepcjy/some_positive_news_on_life_after_30_three_years/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tiokc4/how_true_is_this_for_you/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1qblor3/on_a_lighter_note_reddit_never_fails_to_amuse_me/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ry16db/sounds_good_to_me/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1oqqjbr/good_times/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1sys3no/why_did_our_birthdays_just_feel_so_much_more/",
"http://reddit.com/r/ThirtiesIndia/comments/1nky90c/this_happiness_wont_last_forever/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1n1l7dq/choose_wisely_its_long_journey/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1t6zng9/this_is_accurate/", 
"https://www.reddit.com/r/ThirtiesIndia/comments/1nv1bff/my_cousin_got_rejected_because_he_refused_to_take/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1qdaek0/parents_slowly_become_your_children/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u1ab95/33f_single_mom_by_circumstances_but_today_felt/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tzali9/solo_trip_to_japan/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ubsrlf/34_age_i_am_handling_farming_of_my_father_let/ss",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ucwcyk/34m_35_lpa_to_65_lpa/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tn98ap/cancer_sucks_take_care_of_your_parents_guys/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u9r2i6/my_neighborhood_surveillance_career_ended_today/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u5fbny/this_crux_of_this_sub/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u4r93b/people_here_be_like/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tqp1o8/5_years_ago_my_marriage_broke_my_dad_got_cancer/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u1xaev/never_thought_of_that_before/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tocm5x/maybe_mine_got_roasted/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tptkuk/31f_husband_32m_weve_been_living_separately_for/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u0buuz/came_across_this_video_today_what_do_you_think/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u5obes/monday_blue_guys/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1twxdgb/today_my_sister_turns_35_and_i_wish_i_had_more/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ubir4d/i_like_this_image_s/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u99uuq/make_your_own_happiness/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ubir4d/i_like_this_image_s/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1twm6hz/100_days_of_happiness_21100/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u0jnc1/31m_dating_a_36f_who_earns_10x_more_than_me/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u0cp38/when_high_protein_is_doing_a_lot_of_heavy_lifting/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1trt6e4/im_a_90s_kid_and_im_still_21/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u7zxax/your_partner_not_being_physically_incompatible_is/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ubtkzy/annoying_behaviour_of_my_wife/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1udhgyh/33f_betrayed_by_my_own_divorce_lawyer/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tze5g8/my_quick_fix/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u2pw1c/in_my_30s_i_am_finally_learning_that_boundaries/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1twm6hz/100_days_of_happiness_21100/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1twxdgb/today_my_sister_turns_35_and_i_wish_i_had_more/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u5obes/monday_blue_guys/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u0buuz/came_across_this_video_today_what_do_you_think/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tptkuk/31f_husband_32m_weve_been_living_separately_for/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u99uuq/make_your_own_happiness/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1ubir4d/i_like_this_image_s/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1tshh2h/a_message_to_women_build_your_career/",
"https://www.reddit.com/r/ThirtiesIndia/comments/1u0ssxa/its_official_received_a_legal_notice_from_family/",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",
"",


]

    
    all_users = set()
    
    for url in post_urls:
        users = extract_usernames_from_post(url, max_scrolls=10)
        all_users.update(users)
        human_delay(8, 15)  # Long pause between posts
    
    # Save
    with open("reddit_usernames.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(all_users))
    
    print("\n" + "="*60)
    print(f"🎉 TOTAL UNIQUE USERNAMES: {len(all_users)}")
    print("Saved to reddit_usernames.txt")
    for u in list(all_users)[:60]:
        print(u)
