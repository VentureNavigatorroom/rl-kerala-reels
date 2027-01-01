# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd276', 'pre_round', 'B', 'office', 'ഷെയർ സർട്ടിഫിക്കറ്റ് നഷ്ടപ്പെട്ടാൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ കമ്പനിയുടെ രേഖകളിൽ കാണണം.'), ('V', 'V', 'നേഹ, രേഖകൾ തമ്മിൽ പൊരുത്തക്കേട് ഉണ്ടാകാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ക്യാപ് ടേബിളും ഒരേ പോലെ വേണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ ഇല്ലെങ്കിൽ വലിയ പ്രശ്നം വരും.')],
 'കണക്കുകൾ സൂക്ഷിക്കുക\nരേഖകൾ കൃത്യമാക്കുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='കമ്പനിയുടെ ഷെയർ രേഖകളും ക്യാപ് ടേബിളും തമ്മിൽ വ്യത്യാസം ഉണ്ടായാൽ ഡ്യൂ ഡിലിജൻസിൽ പ്രശ്നമാകും. ഇത് എങ്ങനെ ശരിയാക്കാം?',
 cap_en='If your company share records and cap table do not match, it becomes an issue during due diligence. How to fix this?',
 cap_mg='Kampaniyude share rekakalum cap tableum thammil vyathyasam undayal due diligencil prashnam akum. Ithu engane shariyakam?')

duo('ctd277', 'messy_shares', 'B', 'library', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് എന്നാൽ\nഎന്താണ്?', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ ഓഹരി ഉടമകളുടെ ഔദ്യോഗിക പട്ടികയാണിത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് കമ്പനി തന്നെ സൂക്ഷിക്കേണ്ട പ്രധാന രേഖയാണ്.'), ('A', 'A', 'ക്യാപ് ടേബിളിലെ വിവരങ്ങൾ ഇതിനോട് ഒത്തുപോകണം.'), ('V', 'wide', 'വ്യത്യാസങ്ങൾ ഉണ്ടായാൽ പരിശോധനയിൽ പിടിക്കപ്പെടും.')],
 'കൃത്യമായ പട്ടിക\nപൊരുത്തം ഉറപ്പാക്കുക', topics.CTAS['cap'][1], theme='faq',
 cap_ml='കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ എന്തൊക്കെ വിവരങ്ങൾ ഉണ്ടാകണം? ഇത് ക്യാപ് ടേബിളുമായി എങ്ങനെ ബന്ധപ്പെട്ടിരിക്കുന്നു?',
 cap_en='What details should be in the register of members? How is it connected to the cap table?',
 cap_mg='Kampaniyude register of membersil entokke விவரങ്ങൾ undakan? Ithu cap tableumayi engane bandhappettirikkunnu?')

duo('ctd279', 'demat_due', 'A', 'home', 'PAS-3 ഫയൽ ചെയ്യാൻ വൈകിയാൽ എന്ത്\nസംഭവിക്കും?', [('A', 'wide', 'അരുണേ, ഓഹരികൾ നൽകിയ ശേഷം ആ വിവരം ആർഓസിക്ക് നൽകണം.'), ('V', 'V', 'സ്നേഹേ, ഫോം സമർപ്പിക്കാൻ കൃത്യമായ സമയപരിധി ഉണ്ട്.'), ('A', 'A', 'ഫയലിംഗ് തെറ്റിയാൽ ഇൻവെസ്റ്റർ പരിശോധനയിൽ പ്രശ്നമാകും.'), ('V', 'wide', 'എല്ലാ അലോട്ട്മെന്റും കൃത്യമായി രേഖപ്പെടുത്തുക.')],
 'സമയത്ത് ഫയൽ ചെയ്യുക\nപിഴ ഒഴിവാക്കുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഷെയർ അലോട്ട്മെന്റിന് ശേഷം ആർഓസിക്ക് നൽകേണ്ട ഫോം സമയത്ത് നൽകിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?',
 cap_en='What happens if the form to be given to ROC after share allotment is not submitted on time?',
 cap_mg='Share allotmentinu sesham ROCkku nalkenda form samayathu nalkiyillenkil entu sambhavikkum?')
