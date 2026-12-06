# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd035', 'proprietor_pg', 'A', 'metro', 'പ്രൊപ്രൈറ്റർ പാനും\nബാങ്ക് പേരും ഒന്നല്ലേ?', [('A', 'wide', 'കിരണേ, ഗേറ്റ്\u200cവേ കെവൈസി അപേക്ഷ വീണ്ടും നിരസിക്കപ്പെട്ടു.'), ('V', 'V', 'അഞ്ജലീ, പാൻ രേഖയും ബാങ്ക് അക്കൗണ്ട് പേരും മാറിയതാണോ?'), ('A', 'A', 'പാൻ, ബാങ്ക് അക്കൗണ്ട്, രജിസ്ട്രേഷൻ എന്നിവയിലെ പേര് ഒരേപോലെ വേണം.'), ('V', 'wide', 'പേരിലെ ചെറിയ മാറ്റം പോലും തടസ്സമാകും.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഗേറ്റ്\u200cവേ കെവൈസി അപേക്ഷിക്കുമ്പോൾ പാനും ബാങ്ക് അക്കൗണ്ടും രജിസ്ട്രേഷൻ രേഖയും തമ്മിൽ പേര് കൃത്യമായി ഒത്തുപോകണം. പേരിലെ ചെറിയ അക്ഷരത്തെറ്റ് പോലും അപേക്ഷ നിരസിക്കപ്പെടാൻ കാരണമാകും. ബിസിനസ് തുടങ്ങാൻ നിൽക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='When applying for payment gateway KYC, the name on PAN, bank account, and business registration must match exactly. Even a small mismatch can delay activation. Send this to a friend starting a business.',
 cap_mg='Gateway KYC cheyyumpol PAN, bank account, registration names match aayirikkanam. Small mismatch polum rejection kaaranamaakam. Business thudangunna koottukaaranu ithu ayachukodukkoo.')

