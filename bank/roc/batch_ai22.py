# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rct142', 'llp_owner', 'B', 'home', '3 കാര്യം: എൽ.എൽ.പി ഫയലിംഗ്', [('A', 'wide', 'അരുണേ, എൽ.എൽ.പിക്ക് ഫോം പതിനൊന്നും എട്ടും നൽകണം.'), ('V', 'V', 'സ്നേഹേ, അത് ഏത് മാസങ്ങളിലാണ് നൽകേണ്ടത്?'), ('A', 'A', 'ഫോം പതിനൊന്ന് മെയ് മുപ്പതിനകം നൽകണം.'), ('V', 'wide', 'ഫോം എട്ട് ഒക്ടോബർ മുപ്പതിനകം നൽകണം.')],
 'എൽ.എൽ.പി ഫയലിംഗ്\nകൃത്യസമയത്ത് ചെയ്യുക', topics.CTAS['roc'][1], theme='tip',
 cap_ml='ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പ് ബിസിനസുകൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന തീയതികൾ. ഫോം പതിനൊന്നും എട്ടും നൽകേണ്ട സമയം. ഈ വിവരങ്ങൾ നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important dates for LLP annual filings: Form 11 by May 30 and Form 8 by October 30. Send this reel to a friend with an LLP.',
 cap_mg='LLP filing dates ariyamo? Form 11um Form 8um ethra theeyathikkulkil cheyyanam?')

duo('rcd143', 'dormant_company', 'A', 'classroom', 'മൂന്ന് വർഷം ഫയലിംഗ് ചെയ്തില്ലെങ്കിൽ?', [('A', 'wide', 'ആദർശേ, തുടർച്ചയായി മൂന്ന് വർഷം ഫയലിംഗ് മുടങ്ങി.'), ('V', 'V', 'നിമ്മീ, കമ്പനിക്ക് എന്തെങ്കിലും കുഴപ്പം വരുമോ?'), ('A', 'A', 'ഡയറക്ടർമാർ അഞ്ച് വർഷത്തേക്ക് അയോഗ്യരാകും.'), ('V', 'wide', 'കമ്പനിയുടെ പേര് രജിസ്ട്രിയിൽ നിന്ന് നീക്കം ചെയ്യും.')],
 'തുടർച്ചയായ വീഴ്ച\nകമ്പനിയെ തകർക്കും', topics.CTAS['roc'][1], theme='faq',
 cap_ml='കമ്പനിയുടെ വാർഷിക ഫയലിംഗ് തുടർച്ചയായി മൂന്ന് വർഷം മുടങ്ങിയാൽ ഉണ്ടാകുന്ന ഗുരുതരമായ പ്രത്യാഘാതങ്ങൾ. ഡയറക്ടർമാർക്ക് അഞ്ച് വർഷം വിലക്ക് വരാം.',
 cap_en='Consequences of non-filing for three consecutive years: director disqualification and company strike-off. Are your filings up to date?',
 cap_mg='Three years filing cheyyathirunnal enthum sambhavikkum? Director disqualification kurichu ariyamo?')

duo('rcd144', 'new_company_roc', 'A', 'beach', 'കമ്പനി തുടങ്ങി നൂറ്റെൺപത് ദിവസം', [('A', 'wide', 'നിഖിലേ, പുതിയ കമ്പനി തുടങ്ങി, ബാങ്ക് അക്കൗണ്ടും എടുത്തു.'), ('V', 'V', 'ദിവ്യേ, ഇനി എന്താണ് പെട്ടെന്ന് ചെയ്യേണ്ടത്?'), ('A', 'A', 'പണം നിക്ഷേപിച്ച ശേഷം ഐ.എൻ.സി ഇരുപത് എ നൽകണം.'), ('V', 'wide', 'കമ്പനി തുടങ്ങി നൂറ്റെൺപത് ദിവസത്തിനകം ഇത് വേണം.')],
 'ആദ്യ മാസങ്ങളിൽ തന്നെ\nഈ രേഖ നൽകുക', topics.CTAS['roc'][1], theme='crm',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്താൽ നൂറ്റെൺപത് ദിവസത്തിനകം ചെയ്യേണ്ട നിർബന്ധിത കാര്യം. ഈ വിവരം ഒരു പുതിയ സംരംഭകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='INC-20A filing within 180 days of company incorporation. Send this reel to a friend starting a new company.',
 cap_mg='Company thudangiyaal 180 divasathinakam cheyyendiulla INC-20A filing. Ithu share cheyyu.')

