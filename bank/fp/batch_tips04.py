# fp tips 04 (3 Dec, 08:17 run, session A): fp had 0 unposted tips. theme="tip", 3D scenes. Facts only from topics.FACTS_FP. Never a fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("fpt012", "pre_revenue", "A", "rooftop", "എക്സലിൽ നമ്പറുകൾ.\n\"ഇതെവിടെ നിന്ന്?\"\nഉത്തരമില്ല", [
 ("A","wide","ശ്യാമേ, ഇൻവെസ്റ്റർ പ്രൊജക്ഷൻ ഷീറ്റിലെ ഒരു നമ്പർ ചൂണ്ടി ചോദിച്ചു, ഇതെവിടെ നിന്ന് എന്ന്. ഞാൻ മിണ്ടാതിരുന്നു."),
 ("V","V","ആര്യേ, അസംപ്ഷൻസ് എഴുതിയ ഒരു ഷീറ്റ് ഉണ്ടോ? എത്ര കസ്റ്റമർ, എന്ത് നിരക്ക്, എത്ര വേഗം വളരും."),
 ("A","A","എല്ലാം എന്റെ തലയിലാ."),
 ("V","wide","തലയിൽ നിന്ന് ഷീറ്റിലേക്ക്. ഓരോ നമ്പറിനും ഒരു വരി കാരണം. ഇതുവരെയുള്ള ട്രാക്ഷനുമായി ചേർന്നിരിക്കണം."),
 ("A","A","അപ്പോ ചോദ്യം വന്നാൽ ഷീറ്റ് തുറന്നാൽ മതി."),
 ("V","wide","നമ്പറിന് പിന്നിൽ കാരണം, കാരണത്തിന് പിന്നിൽ ട്രാക്ഷൻ.")],
 "നമ്പറിന് പിന്നിൽ\nഒരു കാരണം", topics.CTA_PROJECTION, theme="tip",
 cap_ml="പ്രൊജക്ഷനിലെ ഒരു നമ്പർ എവിടെ നിന്ന് എന്ന് ചോദിച്ചാൽ ഉത്തരമുണ്ടോ? അസംപ്ഷൻസ് (അനുമാനങ്ങൾ) ഒരു ഷീറ്റിൽ എഴുതുക: എത്ര കസ്റ്റമർ, എന്ത് നിരക്ക്, എത്ര വളർച്ച; ഓരോന്നും ഇതുവരെയുള്ള ട്രാക്ഷനുമായി ചേർന്നിരിക്കണം. നിങ്ങളുടെ അസംപ്ഷൻസ് എഴുതിയിട്ടുണ്ടോ?",
 cap_en="Asked where a number in your projections came from and had no answer? Write your assumptions on one sheet: how many customers, at what rate, how fast you grow, each tied to the traction you already have. Are yours written down?",
 cap_mg="Projection-ile oru number evide ninnu ennu chodichaal uththaramundo? Assumptions oru sheet-il ezhuthuka: ethra customer, enthu nirakku, ethra valarcha; oronnum ithuvareyulla traction-umaayi chernnirikkanam. Ningalude assumptions ezhuthiyittundo?")

duo("fpt013", "bank_loan", "B", "railway", "ലോണിന് പ്രൊജക്ഷൻ.\nമൂന്ന് വർഷം,\nആദ്യ വർഷം മാസം തോറും", [
 ("V","wide","ഷീബേ, ബാങ്ക് മാനേജർ പ്രൊജക്ഷൻ ചോദിച്ചു. മൂന്ന് വർഷത്തെ ഓരോ വർഷത്തിനും ഒരു വരി മതിയോ?"),
 ("A","A","ദിനേശേ, ആദ്യ വർഷം മാസം തോറും വേണം. സീസൺ, ശമ്പളം, ലോൺ തിരിച്ചടവ് എല്ലാം മാസത്തിലാ വരുന്നത്."),
 ("V","V","ലാഭം കാണിച്ചാൽ പോരേ?"),
 ("A","wide","ലാഭം മാത്രം പോരാ. ക്യാഷ് ഫ്ലോ, ബ്രേക്ക്-ഈവൻ, അതായത് ലാഭനഷ്ടമില്ലാത്ത പോയിന്റ്. ബാങ്ക് പ്രോജക്റ്റ് റിപ്പോർട്ടും ചോദിക്കാം."),
 ("V","V","ലാഭം കടലാസിൽ, പണം അക്കൗണ്ടിൽ."),
 ("A","wide","ലോൺ അടയ്ക്കുന്നത് ലാഭം കൊണ്ടല്ല, പണം കൊണ്ട്.")],
 "ലോൺ അടയ്ക്കുന്നത്\nലാഭം കൊണ്ടല്ല,\nപണം കൊണ്ട്", topics.CTA_FORECAST, theme="tip",
 cap_ml="ലോണിന് പ്രൊജക്ഷൻ ചോദിച്ചോ? മൂന്ന് വർഷം, ആദ്യ വർഷം മാസം തോറും: വരുമാനം, ചെലവ്, ലാഭനഷ്ടം, ക്യാഷ് ഫ്ലോ, ബ്രേക്ക്-ഈവൻ (ലാഭനഷ്ടമില്ലാത്ത പോയിന്റ്). ബാങ്ക് പ്രോജക്റ്റ് റിപ്പോർട്ടും ചോദിക്കാം. ലോണിന് പോകുന്ന ഒരു കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Asked for projections for a loan? Three years, month by month for year one: revenue, costs, P&L, cash flow and break-even (the point with no profit and no loss). The bank may also ask for a project report. Send this to a friend applying for a loan.",
 cap_mg="Loan-inu projection chodicho? Moonnu varsham, aadya varsham maasam thorum: varumaanam, chelavu, laabhanashtam, cash flow, break-even (laabhanashtamillaatha point). Bank project report-um chodikkaam. Loan-inu pokunna oru koottukaaranu ayakkoo.")
