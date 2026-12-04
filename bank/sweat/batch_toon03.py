# sweat toon 03 (4 Dec, 08:17 refill, helper B): "ഡെന്നിസിന്റെ ഷെയർ ഡീൽ" eps 7-8, SHORT format (max 4 lines).
# ep7 the weekend developer left: dead equity and buy-back of unvested shares (angle 8); ep8 the agency asks for sweat equity (angle 2, 5).
# Facts only from topics.FACTS_SWEAT. Never say an agency can get sweat equity, never "no tax", no standard %, no company value, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "ഡെന്നിസിന്റെ ഷെയർ ഡീൽ"

toon("swx07", "left_halfway", "A", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "പോയിട്ട് ആറ് മാസം.\nഷെയർ ഇപ്പോഴും\nഅവന്റെ പേരിൽ", [
 ("A", "അമ്മൂമ്മേ, വീക്കെൻഡ് ഡെവലപ്പർ പോയിട്ട് ആറ് മാസം. ഷെയർ ഇപ്പോഴും അവന്റെ പേരിൽ."),
 ("C", "അടുത്ത മാസം ഇൻവെസ്റ്റർ മീറ്റിംഗ്. അവർ ഇത് ചോദിക്കും, ഡെന്നിസേ."),
 ("B", "പോയവരുടെ കയ്യിലെ ഷെയറാണ് ഡെഡ് ഇക്വിറ്റി മോനേ. കരാറിൽ വെസ്റ്റിംഗും ബൈ-ബാക്കും നോക്ക്."),
 ("A", "ഉണ്ട്! വെസ്റ്റ് ആകാത്ത ഷെയർ കമ്പനിക്ക് തിരികെ വാങ്ങാം എന്ന് എഴുതിയിട്ടുണ്ട്.")],
 dict(title="പോയവരുടെ ഷെയർ", rows=[("വെസ്റ്റ് ആയത്", "കരാറും ലീവർ വരിയും പോലെ"), ("വെസ്റ്റ് ആകാത്തത്", "കമ്പനി തിരികെ വാങ്ങും"), ("ഒന്നും എഴുതിയില്ലെങ്കിൽ", "ഡെഡ് ഇക്വിറ്റി")], total=("ഇൻവെസ്റ്ററിന് മുമ്പ്", "ഷെയർ പട്ടിക വൃത്തിയാക്കൂ")),
 ["പോകുന്ന ദിവസം തന്നെ ഷെയറിന്റെ കണക്ക് തീർക്കുക.", "ബൈ-ബാക്ക് വരി ഇല്ലാതെ ആർക്കും ഷെയർ കൊടുക്കരുത്."],
 "പോയവർ പോകട്ടെ,\nഷെയർ കമ്പനിയിൽ നിൽക്കട്ടെ", topics.CTA_DEVSHARE, mentor="B", series=SER, ep=7, next="ഏജൻസി ഷെയർ ചോദിച്ചപ്പോൾ", scene="office", theme="faq",
 cap_ml="ഷെയർ കൊടുത്ത ഡെവലപ്പർ പോയോ? പോയവരുടെ കയ്യിലെ ഷെയർ (ഡെഡ് ഇക്വിറ്റി) ഇൻവെസ്റ്റർമാരെ ആശങ്കപ്പെടുത്തും. വെസ്റ്റിംഗും ഗുഡ് ലീവർ, ബാഡ് ലീവർ വ്യവസ്ഥയും വെസ്റ്റ് ആകാത്ത ഷെയർ കമ്പനി തിരികെ വാങ്ങുന്ന ബൈ-ബാക്ക് വരിയും ഷെയർ കൊടുക്കുന്ന ദിവസം തന്നെ എഴുതുക. നിങ്ങളുടെ ഷെയർ പട്ടികയിൽ പോയവർ ഉണ്ടോ?",
 cap_en="Did a developer you gave shares to leave? Shares held by people no longer involved (dead equity) worry investors. Write vesting, good leaver / bad leaver terms and a buy-back of unvested shares on the day you give the shares. Is anyone who left still on your share list?",
 cap_mg="Share koduttha developer poyo? Poyavarude kayyile share (dead equity) investor-maare aashankappeduttum. Vesting-um good leaver, bad leaver vyavasthayum vest aakaattha share company thirike vaangunna buy-back variyum share kodukkunna divasam thanne ezhuthuka. Ningalude share pattikayil poyavar undo?")

toon("swx08", "agency_equity", "B", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "ഏജൻസി ചോദിച്ചു:\n\"സ്വെറ്റ് ഇക്വിറ്റി\nതരാമോ?\"", [
 ("A", "അമ്മൂമ്മേ, മാർക്കറ്റിംഗ് ഏജൻസിക്ക് പണത്തിന് പകരം സ്വെറ്റ് ഇക്വിറ്റി കൊടുത്താലോ?"),
 ("B", "ഇല്ല മോനേ. സെക്ഷൻ 54 പ്രകാരം സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം."),
 ("C", "എങ്കിൽ ജീവനക്കാർക്കുള്ള ഷെയർ ഓപ്ഷൻ, ഇസോപ്പ്, കൊടുത്താലോ?"),
 ("B", "അതും അവർക്ക് മാത്രം. ഏജൻസിക്ക് പണവും ചെറിയ പങ്കും, അല്ലെങ്കിൽ മൂല്യം നോക്കിയ ഷെയർ.")],
 dict(title="ഏജൻസിക്ക് പങ്ക്", rows=[("സ്വെറ്റ് ഇക്വിറ്റി", "പറ്റില്ല"), ("ഇസോപ്പ്", "പറ്റില്ല"), ("പണം + ചെറിയ വെസ്റ്റിംഗ് ഷെയർ", "ഒരു വഴി"), ("കൺവെർട്ടിബിൾ, ഫാന്റം ഇക്വിറ്റി", "മറ്റ് വഴികൾ")], total=("ഷെയർ ആണെങ്കിൽ", "മൂല്യനിർണയവും അനുമതിയും")),
 ["പേരല്ല, നിയമം നോക്കി വഴി തിരഞ്ഞെടുക്കുക.", "ഏത് വഴിയും ഒരു സിഎയോട് ഉറപ്പിക്കുക."],
 "ഏജൻസി ജീവനക്കാരനല്ല,\nസ്വെറ്റ് ഇക്വിറ്റിയും ഇല്ല", topics.CTA_SWEAT, mentor="B", series=SER, ep=8, next="ഷെയർ കിട്ടിയ ഡെവലപ്പർ വിദേശത്ത്", scene="teashop", theme="faq",
 cap_ml="ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി? കമ്പനീസ് ആക്ട് സെക്ഷൻ 54 പ്രകാരം സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം; ഇസോപ്പും (ESOP: ജീവനക്കാർക്കുള്ള ഷെയർ ഓപ്ഷൻ) പുറത്തുള്ള ഏജൻസിക്ക് പറ്റില്ല. വഴികൾ: ശരിയായി മൂല്യം നോക്കി അനുമതികളോടെ ഷെയർ, പണവും ചെറിയ വെസ്റ്റിംഗ് പങ്കും, കൺവെർട്ടിബിൾ ഏർപ്പാട്, അല്ലെങ്കിൽ ഫാന്റം ഇക്വിറ്റി പോലുള്ള കരാർ പങ്ക്. നിങ്ങളുടെ ഏജൻസി ഷെയർ ചോദിച്ചോ?",
 cap_en="Sweat equity for an agency? Under Section 54 of the Companies Act, sweat equity is only for employees and directors, and ESOPs (employee share options) aren't for outside agencies either. The routes: a properly valued share issue with approvals, cash plus a small vesting stake, a convertible arrangement, or a contract-based upside such as phantom equity. Has your agency asked for shares?",
 cap_mg="Agency-kku sweat equity? Companies Act section 54 prakaaram sweat equity jeevanakkaarkkum director-maarkkum maathram; ESOP-um (jeevanakkaarkkulla share option) puratthulla agency-kku pattilla. Vazhikal: shariyaayi moolyam nokki anumathikalode share, panavum cheriya vesting pankum, convertible erppaadu, allenkil phantom equity polulla karaar pankku. Ningalude agency share chodicho?")
