# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd045', 'online_seller_pg', 'A', 'home', 'അവന് വേഗം കിട്ടി എനിക്ക് വീഡിയോ കോൾ', [('A', 'wide', 'അരുണേ, അവന്റെ ഗേറ്റ്\u200cവേ പെട്ടെന്ന് കിട്ടിയല്ലോ.'), ('V', 'V', 'സ്നേഹേ, നിന്റെ സിപികെവൈസി വിവരങ്ങൾ ഇല്ലായിരുന്നിരിക്കും.'), ('A', 'A', 'പഴയ രേഖകൾ ഇല്ലെങ്കിൽ വീഡിയോ കെവൈസി വരും.'), ('V', 'wide', 'ചോദ്യങ്ങൾക്ക് കൃത്യമായി മറുപടി നൽകുക.')],
 'പഴയ കെവൈസി ഇല്ലെങ്കിൽ\nവീഡിയോ കോൾ വരും', topics.CTAS['pg'][0], theme='crm',
 cap_ml='മുൻപ് കെവൈസി ചെയ്യാത്തവർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്കായി വീഡിയോ കെവൈസി ചെയ്യേണ്ടി വരാറുണ്ട്. ഇത് അറിഞ്ഞിരിക്കുന്നത് നടപടികൾ വേഗത്തിലാക്കാൻ സഹായിക്കും.',
 cap_en="If you don't have existing CKYC records, a video KYC might be required for the payment gateway. Knowing this helps speed up the process.",
 cap_mg='CKYC illengil payment gatewaykku video KYC cheyyendi varum. Ethu process speed aakkum.')

duo('pgd047', 'new_company_pg', 'B', 'gym', 'ഡയറക്ടർ ദുബായിൽ കമ്പനി കൊച്ചിയിൽ', [('A', 'wide', 'ജസ്റ്റിനേ, ഡയറക്ടർ പുറത്താണ്. ആര് ഒപ്പിടും?'), ('V', 'V', 'റിയാ, ബോർഡ് റെസല്യൂഷൻ ഉണ്ടല്ലോ.'), ('A', 'A', 'അതുകൊണ്ട് ഒരാൾക്ക് ചുമതല നൽകാം.'), ('V', 'wide', 'അങ്ങനെ രേഖകൾ സമർപ്പിക്കാം.')],
 'ബോർഡ് റെസല്യൂഷൻ വഴി\nഅധികാരം കൈമാറാം', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഡയറക്ടർ പുറത്താണെങ്കിൽ ബോർഡ് റെസല്യൂഷൻ വഴി ഒരാൾക്ക് ചുമതല നൽകി പേയ്മെന്റ് ഗേറ്റ്\u200cവേ നടപടികൾ പൂർത്തിയാക്കാം. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='If a director is abroad, board resolution can authorize someone to complete payment gateway formalities. Send this to a friend starting a business.',
 cap_mg='Director purathaanel board resolution vazhi oralukku chumathala nalki payment gateway procedures complete cheyyam. Ethu start cheyyunna oru frindinu send cheyyu.')

