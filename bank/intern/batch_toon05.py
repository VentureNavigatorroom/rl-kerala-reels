# intern toon series ep 8 (4 Dec, 08:17 refill), SHORT format. The intern asks for a recommendation letter: only what is true,
# from the mentor's notes of real work (certificate = record of real work). Facts only from topics.FACTS_INTERN. No promised jobs.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('ixx08', 'college_letter', 'B', {'A': 'ലക്ഷ്മി', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'ഇന്റേൺ ചോദിച്ചു:\n"ഒരു ശുപാർശ\nകത്ത് തരാമോ?"', [
 ('C', 'ലക്ഷ്മി ചേച്ചീ, ഉപരിപഠനത്തിന് ഒരു ശുപാർശ കത്ത് തരാമോ? നല്ലതൊക്കെ എഴുതിക്കോ.'),
 ('A', 'അമ്മൂമ്മേ, ഞാൻ എന്ത് എഴുതും? നല്ല കുട്ടിയാണ്, പക്ഷേ ഓർമ്മയിൽ കുറച്ചേ ഉള്ളൂ.'),
 ('B', 'മെന്റർ എഴുതിയ ആഴ്ചക്കുറിപ്പുകൾ എടുക്ക്. ചെയ്ത പണിയും പഠിച്ചതും അതിലുണ്ട്.'),
 ('A', 'അപ്പോൾ സത്യം മാത്രം, ഉദാഹരണം സഹിതം. അതാണ് വിശ്വസിക്കാവുന്ന കത്ത്.')],
 {'title': 'ശുപാർശ കത്ത്', 'rows': [('ആധാരം', 'മെന്ററുടെ കുറിപ്പുകൾ'), ('ഉള്ളടക്കം', 'ചെയ്ത പണി, പഠിച്ചത്'), ('ഭാഷ', 'സത്യം മാത്രം')], 'total': ('ഒപ്പ്', 'ജോലി കണ്ട ആൾ')},
 ['ഓരോ ആഴ്ചയും കുറിപ്പ് എഴുതുക.', 'കാണാത്തത് എഴുതരുത്.'], 'കുറിപ്പുണ്ടെങ്കിൽ\nകത്ത് എളുപ്പം', topics.CTA_INTERNSHIP,
 mentor='B', series='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ', ep=8, next='അപ്രന്റിസിന്റെ ഒരു വർഷം', scene='office', theme='new',
 cap_ml='ഇന്റേൺ ശുപാർശ കത്ത് ചോദിച്ചാൽ ഓർമ്മയിൽ നിന്ന് എഴുതരുത്: മെന്റർ (ഇന്റേണിനെ പഠിപ്പിക്കാൻ ചുമതലയുള്ള ആൾ) ഓരോ ആഴ്ചയും എഴുതിയ കുറിപ്പുകൾ നോക്കി, ചെയ്ത പണിയും പഠിച്ചതും ഉദാഹരണത്തോടെ എഴുതുക. സത്യം മാത്രം. നിങ്ങൾ ഇന്റേണിന്റെ പണി കുറിച്ച് വെക്കാറുണ്ടോ?',
 cap_en="When an intern asks for a recommendation letter, don't write from memory: use the mentor's weekly notes (the mentor is the person responsible for teaching the intern) and write the real work done and what they learned, with examples. Only what is true. Do you keep notes of your interns' work?",
 cap_mg='Intern shupaarsha kathu chodichaal ormmayil ninnu ezhutharuthu: mentor (intern-ine padippikkaan chumathalayulla aal) oro aazhchayum ezhuthiya kurippukal nokki, cheytha paniyum padichathum udaaharanathode ezhuthuka. Sathyam maathram. Ningal intern-inte pani kurichu vekkaarundo?')
