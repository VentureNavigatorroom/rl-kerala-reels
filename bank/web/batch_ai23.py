# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd244', 'online_shop', 'A', 'home', 'ഓൺലൈൻ പേയ്മെന്റ് തുടങ്ങും മുൻപ്\nസൈറ്റ് നോക്കൂ', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ സൈറ്റിൽ ചിലത് വേണം.'), ('V', 'V', 'സ്നേഹേ, കെവൈസി സമയത്ത് വെബ്സൈറ്റിലെ വിവരങ്ങൾ പരിശോധിക്കും.'), ('A', 'A', 'ബന്ധപ്പെടാനുള്ള വിവരങ്ങളും കൃത്യമായ പേജുകളും നിർബന്ധമാണ്.'), ('V', 'wide', 'വിശ്വാസ്യത ഉണ്ടാക്കിയാൽ മാത്രമെ പേയ്മെന്റ് എളുപ്പമാകൂ.')],
 'വിശ്വാസ്യത നൽകണം\nഓൺലൈൻ പേയ്മെന്റിന്', topics.CTAS['web'][1], theme='crm',
 cap_ml='ഓൺലൈൻ പണം സ്വീകരിക്കാൻ വെബ്സൈറ്റിൽ കൃത്യമായ വിവരങ്ങളും പേജുകളും ഉണ്ടായിരിക്കണം.',
 cap_en='Online payment gateways require proper website details during KYC verification.',
 cap_mg='Online payment edkkum mumbe website il detailsum pagesum venam.')

duo('wbd246', 'service_business', 'A', 'library', 'ഡൊമെയ്ൻ നെയിം സ്വന്തം പേരിൽ\nതന്നെയാണോ?', [('A', 'wide', 'അനൂപേ, വെബ്സൈറ്റിന്റെ അഡ്രസ് ആരുടെ പേരിലാണ് എടുത്തത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഡെവലപ്പറുടെ പേരിൽ എടുത്താൽ പിന്നീട് പ്രശ്നമാകും.'), ('A', 'A', 'കമ്പനിയുടെ പേരിൽ തന്നെ ഡൊമെയ്ൻ രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'നിയമപരമായ ഉടമസ്ഥത നമ്മൾ തന്നെ സൂക്ഷിക്കണം.')],
 'ഉടമസ്ഥത വേണം\nനമ്മുടെ പേരിൽ', topics.CTAS['web'][1], theme='new',
 cap_ml='വെബ്സൈറ്റിന്റെ ഡൊമെയ്ൻ എപ്പോഴും നിങ്ങളുടെ ബിസിനസിന്റെ പേരിൽ തന്നെ വാങ്ങി സൂക്ഷിക്കുക.',
 cap_en='Always ensure the website domain is registered under your own business name.',
 cap_mg='Domain name business name il thanne eduthu vakkuka.')

duo('wbd247', 'mvp_founder', 'A', 'metro', 'ആദ്യം വലിയ ആപ്പ് വേണോ അതോ ചെറിയ\nതുടക്കമോ?', [('A', 'wide', 'കിരണേ, തുടക്കത്തിൽ തന്നെ വലിയ ആപ്പ് ഉണ്ടാക്കാൻ നോക്കാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ പതിപ്പാണ് ആദ്യം വേണ്ടത്.'), ('A', 'A', 'ഇതിനെയാണ് എംവിപി എന്ന് വിളിക്കുന്നത്.'), ('V', 'wide', 'ചെറിയ തുടക്കത്തിൽ നിന്ന് കച്ചവടം വളർത്താം.')],
 'ചെറുതായി തുടങ്ങൂ\nവലിയ ലക്ഷ്യത്തിലേക്ക്', topics.CTAS['web'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ വലിയ ആപ്പിന് പകരം ഏറ്റവും ചെറിയ പതിപ്പ് ആദ്യം ഇറക്കുക.',
 cap_en='Start with the smallest version that solves the main problem, known as an MVP.',
 cap_mg='Valiya app aadyam venda, aadyam oru chinna MVP thudanguka.')

duo('wbd249', 'app_idea', 'B', 'beach', 'വെബ്സൈറ്റിൽ ട്രസ്റ്റ് പേജുകൾ\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, കസ്റ്റമർമാർക്ക് വിശ്വാസം വരാൻ ചില പേജുകൾ വേണം.'), ('V', 'V', 'ദിവ്യേ, നിബന്ധനകളും സ്വകാര്യതാ നയങ്ങളും സൈറ്റിൽ ചേർക്കണം.'), ('A', 'A', 'പണം തിരികെ നൽകുന്നതിന്റെ വിവരങ്ങളും വ്യക്തമാക്കണം.'), ('V', 'wide', 'ഇത് ബിസിനസിന് വലിയ വിശ്വാസ്യത നൽകും.')],
 'വിശ്വാസം കൂട്ടാം\nകൃത്യമായ പേജുകളിലൂടെ', topics.CTAS['web'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിൽ നിബന്ധനകളും സ്വകാര്യതാ നയങ്ങളും നൽകുന്നത് കസ്റ്റമർമാരുടെ വിശ്വാസം വർദ്ധിപ്പിക്കും.',
 cap_en='Terms, privacy and refund pages build trust with your website visitors.',
 cap_mg='Terms and privacy pages website il vakkunnathu trust kootum.')

