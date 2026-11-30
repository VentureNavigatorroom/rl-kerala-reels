# Toon batch 04 for fp (1 Dec, 04:17 run), episodes 8-9 of "കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര" (season 2). Facts only from topics.FACTS_FP. No fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("fpx08", "investor_pitch", "B", {"A": "കിരൺ", "B": "അമ്മൂമ്മ", "C": "അനഘ"}, "5 വർഷത്തെ\nപ്രൊജക്ഷൻ. ഓരോ\nവർഷവും ഒറ്റ വരി", [
 ("C", "കിരണേ, 5 വർഷത്തെ പ്രൊജക്ഷൻ റെഡി. ഓരോ വർഷത്തിനും ഒറ്റ വരി. നീളം കൂടിയാൽ ഇൻവെസ്റ്റർ ഉറങ്ങും."),
 ("A", "അമ്മൂമ്മേ, ഇത് മതിയോ?"),
 ("B", "സാധാരണ ചോദിക്കുന്നത് 3 വർഷം. ആദ്യ വർഷം മാസം തോറും. കാരണം ആദ്യ മാസങ്ങളാണ് ഏറ്റവും പ്രധാനം."),
 ("A", "മാസം തോറും എന്ത് കാണിക്കണം?"),
 ("B", "എത്ര കസ്റ്റമർ, എന്ത് ചെലവ്, ആരെ ജോലിക്കെടുക്കും, കയ്യിൽ എത്ര പണം ബാക്കി.")],
 dict(title="പ്രൊജക്ഷന്റെ നീളം", rows=[("ആകെ", "3 വർഷം"), ("ആദ്യ വർഷം", "മാസം തോറും"), ("2, 3 വർഷം", "വർഷം തോറും")], total=("ഒറ്റ വരി പ്ലാൻ", "ചോദ്യം കൂടും")),
 ["ആദ്യ വർഷം മാസം തോറും എഴുതുക.", "ഓരോ സംഖ്യയ്ക്കും കാരണം എഴുതി വെക്കുക."],
 "ആദ്യ വർഷം\nമാസം തോറും", topics.CTA_PROJECTION, mentor="B", series="കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര", ep=8, next="ആദ്യ ജോലിക്കാരൻ", scene="home", theme="faq",
 cap_ml="ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ സാധാരണ 3 വർഷത്തേക്ക്; ആദ്യ വർഷം മാസം തോറും. കസ്റ്റമർ, ചെലവ്, നിയമനം, കയ്യിലെ പണം എന്നിവ മാസം തോറും കാണിക്കുക. നിങ്ങളുടെ പ്രൊജക്ഷൻ എങ്ങനെ?",
 cap_en="Financial projections usually cover 3 years, month by month for year 1. Show customers, costs, hiring and cash in hand for each month. How is yours laid out?",
 cap_mg="Financial projection saadhaarana 3 varshathekku; aadya varsham maasam thorum. Customer, chelavu, niyamanam, kayyile panam ennivayokke maasam thorum kaanikkuka. Ningalude projection engane?")

toon("fpx09", "early_revenue", "B", {"A": "കിരൺ", "B": "അമ്മൂമ്മ", "C": "അനഘ"}, "പ്രൊജക്ഷനിൽ\nവരുമാനം കൂടി.\nസ്റ്റാഫ് അതേ 2 പേർ", [
 ("C", "കിരണേ, മൂന്നാം വർഷം കസ്റ്റമർ പത്തിരട്ടി. സ്റ്റാഫ് ഇപ്പോഴും നമ്മൾ രണ്ട് പേർ മാത്രം. അടിപൊളി ലാഭം!"),
 ("A", "അമ്മൂമ്മേ, ഇത് ശരിയാണോ?"),
 ("B", "കസ്റ്റമർ കൂടിയാൽ ജോലിയും കൂടും. ആരെ, എപ്പോൾ ജോലിക്കെടുക്കും, അവരുടെ ശമ്പളം എന്ന് ചെലവിൽ കാണിക്കണം."),
 ("C", "അപ്പോ ലാഭം കുറയില്ലേ?"),
 ("B", "കുറയും. പക്ഷേ അതാണ് സത്യം. ഊതിപ്പെരുപ്പിച്ച സംഖ്യ കണ്ടാൽ ഇൻവെസ്റ്ററുടെ വിശ്വാസം പോകും.")],
 dict(title="വളർച്ചയോടൊപ്പം ചെലവ്", rows=[("കസ്റ്റമർ കൂടുന്നു", "ജോലി കൂടുന്നു"), ("പുതിയ നിയമനം", "ശമ്പളച്ചെലവ്"), ("ലാഭം", "യാഥാർത്ഥ്യത്തോടെ")], total=("സ്റ്റാഫ് ഇല്ലാത്ത വളർച്ച", "വിശ്വാസം പോകും")),
 ["വരുമാനം കൂടുമ്പോൾ ആ വളർച്ചയ്ക്ക് വേണ്ട ആളുകളെയും ചേർക്കുക.", "സത്യമുള്ള ചെറിയ ലാഭം, ഊതിയ വലിയ ലാഭത്തേക്കാൾ നല്ലത്."],
 "വളർച്ചയ്ക്കൊപ്പം\nആളും ചെലവും", topics.CTA_FORECAST, mentor="B", series="കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര", ep=9, next="ക്യാഷ് തീരുന്ന മാസം", scene="home", theme="faq",
 cap_ml="പ്രൊജക്ഷനിൽ വരുമാനം കൂടുമ്പോൾ ആ ജോലി ചെയ്യാൻ വേണ്ട ആളുകളുടെ നിയമനവും ശമ്പളച്ചെലവും കാണിക്കണം. ഊതിപ്പെരുപ്പിച്ച ലാഭം ഇൻവെസ്റ്ററുടെ വിശ്വാസം കളയും. നിങ്ങളുടെ പ്രൊജക്ഷനിൽ നിയമന പ്ലാൻ ഉണ്ടോ?",
 cap_en="When revenue grows in your projections, show the hiring and salary costs needed to deliver it. Inflated profits lose an investor's trust. Does your projection include a hiring plan?",
 cap_mg="Projection-il varumaanam koodumbol aa joli cheyyaan venda aalukalude niyamanavum shambalachelavum kaanikkanam. Oothiperuppicha laabham investor-ude vishvaasam kalayum. Ningalude projection-il niyamana plan undo?")
