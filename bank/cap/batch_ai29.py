# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd252', 'messy_shares', 'A', 'library', 'ആർക്കൊക്കെ എത്ര ഷെയർ ഉണ്ട്\nക്യാപ് ടേബിൾ നോക്കിയാൽ അറിയാമോ?', [('A', 'wide', 'അനൂപേ, ആർക്കൊക്കെ എത്ര ഓഹരികൾ ഉണ്ടെന്ന് അറിയണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫൗണ്ടർമാർക്കും ഇൻവെസ്റ്റർമാർക്കും എത്ര വീതമുണ്ട്?'), ('A', 'A', 'കമ്പനിയുടെ രേഖകളുമായി ഇത് ഒത്തുപോകണം.'), ('V', 'wide', 'രണ്ടും തമ്മിൽ വ്യത്യാസം വന്നാൽ വലിയ പ്രശ്നമാണ്.')],
 'കണക്കുകൾ തമ്മിൽ\nവ്യത്യാസം ഉണ്ടാകരുത്', topics.CTAS['cap'][1], theme='faq',
 cap_ml='ക്യാപ് ടേബിളും കമ്പനിയുടെ രജിസ്റ്ററും തമ്മിൽ കണക്കുകൾ ഒത്തുപോകേണ്ടത് എങ്ങനെയെന്ന് അറിയാം. SHARES എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Understand how the cap table must match the company records. Comment SHARES',
 cap_mg='Cap table-um company register-um thammil kanakkukal othupogunnathu enganeyaennu ariyaam. SHARES ennu comment cheyyuu')

duo('ctd253', 'share_transfer', 'A', 'rooftop', 'പുതിയ ഓഹരികൾ നൽകിയോ\nROC ഫയലിംഗ് മറന്നോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ ഓഹരികൾ അലോട്ട് ചെയ്തു കഴിഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഫോം പി.എ.എസ്-ത്രീ നൽകാൻ മറന്നോ?'), ('A', 'A', 'ഓഹരി നൽകിയ ശേഷം ഇത് കൃത്യമായി ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കമ്പനിക്ക് വലിയ പിഴ വരാം.')],
 'കൃത്യസമയത്ത് തന്നെ\nഫയലിംഗ് പൂർത്തിയാക്കുക', topics.CTAS['cap'][0], theme='new',
 cap_ml='ഓഹരികൾ നൽകിയ ശേഷം ആർ.ഒ.സിയിൽ ഫയൽ ചെയ്യേണ്ട ഫോം പി.എ.എസ്-ത്രീയെ കുറിച്ച് അറിയാം. CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Learn about filing form PAS-3 after allotting shares. Comment CAPTABLE',
 cap_mg='Shares nalkiya sesham ROC-yil file cheyyenda form PAS-3 kurichu ariyaam. CAPTABLE ennu comment cheyyuu')

duo('ctd255', 'founder_split', 'A', 'office', 'തുടക്കത്തിൽ കൊടുത്ത വാക്ക്\nകണക്കിൽ വരുമോ?', [('A', 'wide', 'രാഹുലേ, തുടക്കത്തിൽ സഹായിച്ചവർക്ക് ഓഹരി വാഗ്ദാനം ചെയ്തു.'), ('V', 'V', 'നേഹ, വാക്കുകൾ മാത്രം പറഞ്ഞാൽ മതിയോ?'), ('A', 'A', 'എല്ലാം രേഖാമൂലം എഴുതി തയ്യാറാക്കണം.'), ('V', 'wide', 'അനുമതികൾ കൃത്യമായി വാങ്ങി വെക്കണം.')],
 'വാഗ്ദാനങ്ങൾ എല്ലാം\nഎഴുതി സൂക്ഷിക്കുക', topics.CTAS['cap'][1], theme='faq',
 cap_ml='ആദ്യകാല സഹായികൾക്കും ഉപദേശകർക്കും നൽകുന്ന ഓഹരി വാഗ്ദാനങ്ങൾ എങ്ങനെ രേഖപ്പെടുത്തണം എന്ന് അറിയാം. SHARES എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Learn how to properly document share promises made to early helpers. Comment SHARES',
 cap_mg='Aadyakaala sahayikalukkum upadeshtakkalkum nalkunna share vagdanamgal engane rekhappaduthanam ennu ariyaam. SHARES ennu comment cheyyuu')

duo('ctd256', 'share_transfer', 'A', 'classroom', 'ഓഹരി കൈമാറ്റം കഴിഞ്ഞു\nപിന്നെ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ആദർശേ, കമ്പനിയുടെ ഓഹരികൾ കൈമാറ്റം ചെയ്തു.'), ('V', 'V', 'നിമ്മീ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ ഇത് ചേർത്തോ?'), ('A', 'A', 'കൈമാറ്റ വിവരങ്ങൾ ROC-യെ അറിയിക്കണം.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പൂർത്തിയാക്കുക.')],
 'കൈമാറ്റങ്ങൾ എല്ലാം\nരേഖകളിൽ വരുത്തുക', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ. SHARES എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Send this reel to your friend who is starting a new business. Comment SHARES',
 cap_mg='Ee reel puthiya business thudangunna ningalude koottukaran ayachu kodukku. SHARES ennu comment cheyyuu')

