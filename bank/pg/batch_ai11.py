# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd064', 'proprietor_pg', 'A', 'office', 'കടയുടെ പാനും ബാങ്കും വേറെ പേരിലാണോ?', [('A', 'wide', 'രാഹുലേ, കടയുടെ പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും വേറെയാ.'), ('V', 'V', 'നേഹ, അതുകൊണ്ട് ഗേറ്റ്\u200cവേ കിട്ടാൻ വൈകുമോ?'), ('A', 'A', 'പേര് മാറിയാൽ ഗേറ്റ്\u200cവേ തടയും അല്ലെങ്കിൽ വൈകും.'), ('V', 'wide', 'പാനും ബാങ്കും കടയുടെ പേരിൽ തന്നെ വേണം.')],
 'പേര് ഒന്നുപോലെ നോക്കൂ,\nഗേറ്റ്\u200cവേ എളുപ്പമാക്കൂ.', topics.CTAS['pg'][1], theme='crm',
 cap_ml='കടയുടെ പാനും ബാങ്ക് അക്കൗണ്ടും ഒരേ പേരിൽ ആയിരിക്കണം. അല്ലെങ്കിൽ ഗേറ്റ്\u200cവേ കിട്ടാൻ വൈകും. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Business PAN and bank account must be in the exact same name to avoid gateway delays. Send this to someone who needs it.',
 cap_mg='Kadayude panum bankum ore peril ayirikkanam. Send this to someone who needs it.')

desk('pgk001', 'online_seller_pg', 'A', 'ഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിച്ചു.\nആദ്യം നോക്കേണ്ടത്', [('W', 'wide', 'സത്യം പറ, ഗേറ്റ്\u200cവേ കിട്ടില്ലേ? ഞാൻ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പാനിലെ പേരും ബാങ്ക് അക്കൗണ്ട് പേരും നീ നോക്ക്.'), ('W', 'close', 'രണ്ടും എന്റെ പേരിലല്ലേ? അതിൽ എന്താണ് മാറാൻ ഉള്ളത്?'), ('K', 'panel:bank', 'ഉമ ചെയ്തത് പോലെ പാൻ, ബാങ്ക്, രജിസ്ട്രേഷൻ എന്നിവയിൽ ഒരേ പേര് വരണം.'), ('K', 'panel:cross', 'അവൾ സ്പെല്ലിംഗ് മാറ്റിയപ്പോൾ ഗേറ്റ്\u200cവേ ആക്ടിവേഷൻ വൈകി.'), ('W', 'think:docs', 'അപ്പോൾ പേര് കൃത്യമായാൽ ആക്ടിവേഷൻ നടക്കുമോ?'), ('K', 'panel:phone', 'സി\u200cകെ\u200cവൈ\u200cസി ഉണ്ടെങ്കിൽ വേഗത്തിൽ നടക്കും. അല്ലെങ്കിൽ വീഡിയോ കെ\u200cവൈ\u200cസി.'), ('K', 'panel:shield', 'എല്ലാ ഗേറ്റ്\u200cവേകളും ആർ\u200cബി\u200cഐ നിയമപ്രകാരം കെ\u200cവൈ\u200cസി നടത്തും.'), ('W', 'gag:papers', 'ഇത്രയും രേഖകൾ പരിശോധിക്കണോ! ആകെ കൺഫ്യൂഷൻ ആയല്ലോ!'), ('K', 'wide', 'പ്രൊപ്രൈറ്റർക്ക് ഐഡന്റിറ്റിയും ബാങ്ക് വിവരങ്ങളും ബിസിനസ് പ്രൂഫും മതി.'), ('W', 'close', 'ശരിയാണ്, ഞാൻ ആ പേര് ഒന്നുകൂടി ഒത്തുനോക്കട്ടെ.')],
 'പേരും രേഖകളും ഒരേപോലെയാക്കൂ\nബിസിനസ് വേഗത്തിൽ തുടങ്ങൂ', topics.CTAS['pg'][1], example='ഉമ', theme='faq', opener='rejected',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കെ\u200cവൈ\u200cസിക്ക് പാൻ കാർഡ്, ബാങ്ക് അക്കൗണ്ട്, രജിസ്ട്രേഷൻ എന്നിവയിൽ ഒരേ പേര് തന്നെ വരണം. പ്രൊപ്രൈറ്റർമാർക്ക് ഐഡന്റിറ്റി, അഡ്രസ് പ്രൂഫുകൾക്കൊപ്പം ബിസിനസ് രേഖയും നിർബന്ധമാണ്. നിങ്ങളുടെ രേഖകൾ കൃത്യമാണോ?',
 cap_en='For payment gateway KYC, ensure the business name matches exactly on your PAN, bank account, and registration documents. Proprietors need identity and address proof along with business verification. Is your documentation ready?',
 cap_mg='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കെ\u200cവൈ\u200cസിക്ക് പാൻ കാർഡിലും ബാങ്കിലും ഒരേ പേര് വേണോ?')

desk('pgk002', 'new_company_pg', 'A', 'പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ?\nഈ രേഖകൾ വേണം', [('W', 'wide', 'സത്യം പറ, പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ കിട്ടാൻ വലിയ പാടാണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പുതിയ നിയമങ്ങൾ നീ അറിഞ്ഞില്ലേ?'), ('W', 'close', 'സി\u200cഐ\u200cഎൻ നമ്പർ ഒക്കെ കിട്ടി. പിന്നെന്താണ് വേണ്ടത്?'), ('K', 'panel:docs', 'സിമി ചെയ്തത് പോലെ എം\u200cഒ\u200cഎ, എ\u200cഒ\u200cഎ രേഖകൾ നൽകണം.'), ('K', 'panel:signature', 'അവൾ ബോർഡ് റെസല്യൂഷനും ഓഹരിയുള്ളവരുടെ വിവരങ്ങളും നൽകി.'), ('W', 'think:laptop', 'വെബ്സൈറ്റിൽ പോളിസി പേജുകൾ ഇപ്പോൾ തന്നെ വേണോ?'), ('K', 'panel:tick', 'ചില ഗേറ്റ്\u200cവേകളിൽ അത് നിർബന്ധമില്ല. വെബ്സൈറ്റ് വിവരങ്ങൾ വേണം.'), ('K', 'panel:bank', 'കമ്പനിയുടെ പേരിലുള്ള ബാങ്ക് അക്കൗണ്ടിലേക്ക് മാത്രമേ സെറ്റിൽമെന്റ് വരൂ.'), ('W', 'gag:shake', 'ഇത്രയും നിയമങ്ങൾ ഓരോ വർഷവും മാറിക്കൊണ്ടിരിക്കുകയാണോ!'), ('K', 'wide', 'അതെ. രേഖകൾ കൃത്യമായാൽ പേടിക്കേണ്ടതില്ല.'), ('W', 'close', 'എന്നാൽ എം\u200cഒ\u200cഎ കൂടി ഒന്ന് എടുത്തു വെക്കട്ടെ.')],
 'കമ്പനി രേഖകൾ കൃത്യമാക്കൂ\nഗേറ്റ്\u200cവേ എളുപ്പമാക്കൂ', topics.CTAS['pg'][0], example='സിമി', theme='new', opener='office',
 cap_ml='2026 ജനുവരി മുതൽ കമ്പനികൾക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ എം\u200cഒ\u200cഎ, എ\u200cഒ\u200cഎ രേഖകൾ കൂടി ആവശ്യമാണ്. പത്ത് ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവർ യു\u200cബി\u200cഒ ഡിക്ലറേഷൻ നൽകണം. നിങ്ങളുടെ കമ്പനി രേഖകൾ തയ്യാറാണോ?',
 cap_en='From Jan 2026, companies need to submit MOA and AOA for payment gateway onboarding. Shareholders with over 10% stake must provide a UBO declaration. Are your company documents up to date?',
 cap_mg='പുതിയ കമ്പനികൾക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ എന്തൊക്കെ വേണം?')

