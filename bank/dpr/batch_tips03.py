# dpr tips 03 (3 Dec), theme="tip". Facts only from topics.FACTS_DPR. Never a loan, sanction, subsidy or timeline promise; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR

# tip: write sales as three numbers multiplied, each with a reason, not one guessed figure
duo('dpt006', 'mudra_dpr', 'B', 'hospital', '"മാസം വിൽപ്പന\nഒരു ലക്ഷം"\nബാങ്ക്: "എങ്ങനെ?"', [('A', 'wide', 'ജോസഫേ, റിപ്പോർട്ടിൽ മാസം ഒരു ലക്ഷം വിൽപ്പന എന്ന് എഴുതി. ബാങ്ക് ചോദിച്ചു, ഈ അക്കം എവിടെ നിന്ന്?'), ('V', 'V', 'ലക്ഷ്മീ, വിൽപ്പന ഒറ്റ അക്കമായി എഴുതരുത്. മൂന്ന് അക്കം ഗുണിച്ച് കാണിക്കണം.'), ('A', 'A', 'ഏതൊക്കെ മൂന്ന്?'), ('V', 'V', 'ദിവസം എത്ര എണ്ണം വിൽക്കും, ഒന്നിന് കിട്ടുന്ന തുക, മാസം എത്ര ദിവസം തുറക്കും. ഓരോന്നിനും ഒരു കാരണം എഴുതുക.'), ('A', 'wide', 'അപ്പോൾ ബാങ്ക് ഓരോ അക്കവും ചോദിച്ചാൽ എനിക്ക് ഉത്തരമുണ്ട്.'), ('V', 'wide', 'ഒറ്റ അക്കം ഊഹം, മൂന്ന് അക്കം കണക്ക്.')],
 'ഒറ്റ അക്കം ഊഹം,\nമൂന്ന് അക്കം കണക്ക്', CTA_PROJECTREPORT, theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടിൽ വിൽപ്പന ഒറ്റ അക്കമായി എഴുതിയാൽ ബാങ്ക് ചോദ്യം ചോദിക്കും. ദിവസം എത്ര എണ്ണം, ഒന്നിന് കിട്ടുന്ന തുക, മാസം എത്ര ദിവസം എന്ന് ഗുണിച്ച് കാണിക്കൂ, ഓരോന്നിനും കാരണവും എഴുതൂ. നിങ്ങളുടെ ബിസിനസിന്റെ മൂന്ന് അക്കം ഏതാണ്?',
 cap_en='Writing sales in a project report as one round figure invites questions from the bank. Show it as three numbers multiplied: units sold a day, the amount you get per unit, and days open a month, with a reason for each. What are your three numbers?',
 cap_mg='Project reportil vilppana otta akkamaayi ezhuthiyaal bank chodyam chodikkum. Divasam ethra ennam, onninu kittunna thuka, maasam ethra divasam ennu gunicchu kaanikkoo, oronninum kaaranavum ezhuthoo. Ningalude moonnu akkam ethaanu?')

# tip: someone else prepared the report; the owner must still know four numbers and where they came from
duo('dpt007', 'term_loan', 'A', 'beach', 'റിപ്പോർട്ട് ഉണ്ടാക്കിയത്\nമറ്റൊരാൾ.\nചോദ്യം നിങ്ങളോട്', [('A', 'wide', 'നിഖിലേ, റിപ്പോർട്ട് മുഴുവൻ ഒരു സുഹൃത്താണ് തയ്യാറാക്കിയത്. നാളെ ബാങ്ക് മാനേജറെ കാണണം.'), ('V', 'V', 'ദിവ്യേ, മാനേജർ ചോദിക്കുന്നത് നിന്നോടാണ്. നാല് അക്കം നിനക്ക് മനപ്പാഠം വേണം.'), ('A', 'A', 'ഏതൊക്കെ നാല്?'), ('V', 'V', 'ആകെ പ്രോജക്ട് ചെലവ്, അതിൽ നിന്റെ വിഹിതം, ചോദിക്കുന്ന ലോൺ, ആദ്യ വർഷത്തെ വിൽപ്പന. ഓരോന്നും എങ്ങനെ വന്നു എന്നും.'), ('A', 'wide', 'ഞാൻ പറയുന്നതും റിപ്പോർട്ടിലുള്ളതും ഒന്നായിരിക്കണം, അല്ലേ?'), ('V', 'wide', 'റിപ്പോർട്ട് ആരുടേതായാലും, ഉത്തരം നിന്റേത്.')],
 'റിപ്പോർട്ട് ആരുടേതായാലും,\nഉത്തരം നിന്റേത്', CTA_DPR, theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് മറ്റൊരാൾ തയ്യാറാക്കിയാലും ബാങ്ക് ചോദിക്കുന്നത് നിങ്ങളോടാണ്. ആകെ പ്രോജക്ട് ചെലവ്, സ്വന്തം വിഹിതം, ചോദിക്കുന്ന ലോൺ, ആദ്യ വർഷത്തെ വിൽപ്പന: ഈ നാലും എങ്ങനെ വന്നു എന്ന് അറിഞ്ഞിട്ട് പോകൂ. ഇതിൽ ഏതാണ് നിങ്ങൾക്ക് ഉറപ്പില്ലാത്തത്?',
 cap_en='Even if someone else prepared your project report, the bank asks you. Know four numbers and where they came from: total project cost, your own contribution, the loan you ask for, and first-year sales. Which one are you unsure of?',
 cap_mg='Project report mattoraal thayyaaraakkiyaalum bank chodikkunnathu ningalodaanu. Aake project chelavu, swantham vihitham, chodikkunna loan, aadya varshatthe vilppana: ee naalum engane vannu ennu arinjittu pokoo. Ithil ethaanu ningalkku urappillaatthathu?')
