# staff toon 02 (3 Dec, 08:17 run): "സുമയ്യയുടെ ആദ്യ ടീം" eps 5-6 (exit: laptop, data, accounts; non-solicit during employment vs post-exit non-compete).
# Facts only from topics.FACTS_STAFF. Never promise a clause will be enforced; no stamp duty, salary figures or prices; disputes to a labour-law professional.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "സുമയ്യയുടെ ആദ്യ ടീം"

toon("sax05", "staff_left", "B", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ"}, "സ്റ്റാഫ് പോയി.\nലാപ്ടോപ്പും\nകസ്റ്റമർ ലിസ്റ്റും കൂടെ", [
 ("A", "ഉമ്മൂമ്മാ, ഡിസൈനർ ജോലി വിട്ടു. കമ്പനി ലാപ്ടോപ്പ് തിരിച്ചു തന്നില്ല. ഇമെയിലും ഡ്രൈവും ഇപ്പോഴും തുറന്ന് കിടക്കുന്നു."),
 ("B", "മോളേ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ പോകുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ടുകളും തിരിച്ചേൽപ്പിക്കണം എന്ന് എഴുതിയിരുന്നോ?"),
 ("A", "ഇല്ല. രഹസ്യസ്വഭാവം, ജോലിയിൽ ചെയ്ത പണി കമ്പനിക്ക്, അതും ഇല്ല."),
 ("B", "ഇനി ഓരോ ലെറ്ററിലും മൂന്നും: രഹസ്യസ്വഭാവം, ചെയ്ത പണിയുടെ ഐപി കമ്പനിക്ക്, പോകുമ്പോൾ എല്ലാം തിരിച്ച്."),
 ("A", "ഇന്ന് തന്നെ അവളുടെ എല്ലാ ആക്സസും ഓഫ് ചെയ്യട്ടെ."),
 ("B", "അതാദ്യം. അവസാന ദിവസം തന്നെ ആക്സസ് ഓഫ്, അടുത്ത ആഴ്ചയല്ല.")],
 dict(title="സ്റ്റാഫ് പോകുമ്പോൾ", rows=[("ലാപ്ടോപ്പ്, ഫോൺ", "തിരിച്ച്"), ("ഇമെയിൽ, ഡ്രൈവ്", "അന്ന് തന്നെ ഓഫ്"), ("ചെയ്ത പണി", "കമ്പനിയുടെ ഐപി")], total=("ലെറ്ററിൽ", "ആദ്യ ദിവസം തന്നെ എഴുതുക")),
 ["പോകുന്ന ദിവസത്തെ നിയമം വരുന്ന ദിവസം എഴുതുക.", "ആക്സസ് ഓഫ് ചെയ്യാൻ ഒരു ദിവസം പോലും വൈകരുത്."],
 "വരുന്ന ദിവസം എഴുതണം,\nപോകുന്ന ദിവസത്തെ നിയമം", topics.CTA_STAFF, mentor="B", series=SER, ep=5, next="ജോലി വിട്ടാൽ എതിരാളിയുടെ അടുത്ത്?", scene="shop", theme="faq",
 cap_ml="സ്റ്റാഫ് പോയിട്ടും ലാപ്ടോപ്പും ഇമെയിലും തിരിച്ചു കിട്ടിയില്ലേ? അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ആദ്യ ദിവസം തന്നെ: രഹസ്യസ്വഭാവം, ജോലിയിൽ ചെയ്ത എല്ലാ പണിയുടെയും ഐപി കമ്പനിക്ക്, പോകുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ടുകളും തിരിച്ച്. അവസാന ദിവസം തന്നെ ആക്സസ് ഓഫ്. നിങ്ങളുടെ ലെറ്ററിൽ ഇവയുണ്ടോ?",
 cap_en="Staff left and the laptop and email never came back? Write it into the appointment letter from day one: confidentiality, all work and IP made on the job belongs to the company, and laptops, data and accounts are returned on exit. Switch off access on the last day. Does your letter have these?",
 cap_mg="Staff poyittum laptop-um email-um thirichu kittiyille? Appointment letter-il aadya divasam thanne: rahasyaswabhaavam, joliyil cheytha ella paniyudeyum IP company-kku, pokumbol laptop-um data-yum accounts-um thirichu. Avasaana divasam thanne access off. Ningalude letter-il ivayundo?")

toon("sax06", "staff_left", "A", {"A": "സുമയ്യ", "B": "ഉമ്മൂമ്മ"}, "\"പോയാൽ രണ്ട് വർഷം\nഈ നാട്ടിൽ ഇതേ പണി\nചെയ്യരുത്\"", [
 ("A", "ഉമ്മൂമ്മാ, പുതിയ ലെറ്ററിൽ എഴുതട്ടെ: ജോലി വിട്ടാൽ രണ്ട് വർഷം ഈ നാട്ടിൽ ഇതേ പണി ചെയ്യരുത് എന്ന്. എതിരാളിയുടെ അടുത്ത് പോകില്ലല്ലോ."),
 ("B", "മോളേ, ജോലി വിട്ട ശേഷമുള്ള ഇത്തരം നോൺ-കോമ്പീറ്റ് പൊതുവെ സാധുവല്ല. കരാർ നിയമത്തിലെ സെക്ഷൻ 27."),
 ("A", "അപ്പോ ബിസിനസ് എങ്ങനെ കാക്കും?"),
 ("B", "ജോലി ചെയ്യുന്ന കാലത്ത് നമ്മുടെ ക്ലയന്റുകളെയും സ്റ്റാഫിനെയും വലിക്കരുത് എന്ന വരി. പിന്നെ രഹസ്യസ്വഭാവവും ഐപി കൈമാറ്റവും."),
 ("A", "പോയ ശേഷം കെട്ടല്ല, ഉള്ള കാലത്തെ സംരക്ഷണം."),
 ("B", "അതുതന്നെ. സംശയം വന്നാൽ ലേബർ നിയമം അറിയുന്ന ആളെ കാണ്.")],
 dict(title="ബിസിനസ് കാക്കാൻ", rows=[("ജോലി വിട്ട ശേഷം നോൺ-കോമ്പീറ്റ്", "പൊതുവെ സാധുവല്ല"), ("ജോലിക്കാലത്ത് നോൺ-സോളിസിറ്റ്", "എഴുതാം"), ("രഹസ്യസ്വഭാവം, ഐപി", "എഴുതണം")], total=("സംരക്ഷണം", "ഉള്ള കാലത്ത്, എഴുതി")),
 ["പോയവരെ കെട്ടിയിടാനല്ല, ഉള്ളവരോടൊപ്പം രഹസ്യം കാക്കാൻ എഴുതുക.", "ടെംപ്ലേറ്റിലെ വരി കണ്ണടച്ച് പകർത്തരുത്."],
 "പോയവരെ കെട്ടാനല്ല,\nരഹസ്യം കാക്കാൻ", topics.CTA_OFFERLETTER, mentor="B", series=SER, ep=6, next="സ്റ്റാമ്പ് ഇല്ലാത്ത ലെറ്റർ", scene="home", theme="faq",
 cap_ml="\"ജോലി വിട്ടാൽ രണ്ട് വർഷം ഇതേ പണി ചെയ്യരുത്\" എന്ന് എഴുതാൻ പോകുന്നോ? ജോലി വിട്ട ശേഷമുള്ള നോൺ-കോമ്പീറ്റ് ഇന്ത്യയിൽ പൊതുവെ സാധുവല്ല (കരാർ നിയമം സെക്ഷൻ 27). പകരം: ജോലിക്കാലത്ത് ക്ലയന്റുകളെയും സ്റ്റാഫിനെയും വലിക്കരുത് എന്ന വരി, രഹസ്യസ്വഭാവം, ഐപി കൈമാറ്റം. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ലെറ്ററിൽ എന്താ ഉള്ളത്?",
 cap_en="About to write 'no similar work for two years after leaving'? Post-employment non-competes are generally void in India (Section 27, Indian Contract Act). Protect the business instead with non-solicitation of clients and staff during employment, confidentiality and IP assignment. General information, not legal advice. What does your letter say?",
 cap_mg="'Joli vittaal randu varsham ithe pani cheyyaruthu' ennu ezhuthaan pokunno? Joli vitta seshamulla non-compete Indiayil pothuve saadhuvalla (Contract Act Section 27). Pakaram: jolikkaalathu clients-ineyum staff-ineyum valikkaruthu enna vari, rahasyaswabhaavam, IP kaimaattam. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude letter-il enthaa ullathu?")
