# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd207', 'pre_round', 'B', 'office', 'ആര്ക്ക് എത്ര ഷെയർ\nകണക്കിൽ ഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, ആദ്യം കൂടെ നിന്നവർക്ക് വാക്കാൽ ഷെയർ കൊടുത്തു.'), ('V', 'V', 'നേഹ, രേഖകളിൽ ഇത് ചേർത്തില്ലെങ്കിൽ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ ഇത് കാണിക്കണം.'), ('V', 'wide', 'വാക്ക് മാത്രം പോരാ, രേഖകൾ കൃത്യമായി സൂക്ഷിക്കണം.')],
 'വാക്കുകൾ മറക്കപ്പെടാം\nരേഖകൾ നിലനിൽക്കും', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയിൽ ആർക്കൊക്കെ എത്ര ഓഹരികൾ ഉണ്ടെന്ന് വ്യക്തമായ രേഖകൾ ഉണ്ടായിരിക്കണം. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ ഇത് കൃത്യമായി രേഖപ്പെടുത്തണം. നിങ്ങളുടെ കമ്പനിയുടെ ഓഹരി വിവരങ്ങൾ ശരിയായി സൂക്ഷിക്കാറുണ്ടോ?',
 cap_en='Make sure share ownership is clearly documented in the company records. Proper documentation avoids future disputes. How do you manage your share records?',
 cap_mg='Kampaniyile ohari vivarangal sariyayi suthikkunnundo? Register of membersil ithu kandikkam. Ningalude company details share cheyyu.')

duo('ctd209', 'share_transfer', 'A', 'rooftop', 'ഷെയർ കൈമാറി,\nപിന്നെ ഫയൽ നൽകിയോ?', [('A', 'wide', 'ശ്യാമേ, ഓഹരികൾ മറ്റൊരാൾക്ക് കൈമാറി.'), ('V', 'V', 'ആര്യേ, അതിന് ശേഷം ആരെങ്കിലും ഫയൽ നൽകിയോ?'), ('A', 'A', 'ആർസിസിയിൽ കൃത്യമായി വിവരം നൽകേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഫയലിംഗ് വൈകിയാൽ പിന്നീട് പ്രശ്നമാകും.')],
 'കൈമാറ്റം കഴിഞ്ഞാൽ\nഫയലിംഗ് വേണം', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഓഹരികൾ കൈമാറുമ്പോൾ ആർസിസിയിൽ കൃത്യമായ ഫോമുകൾ സമർപ്പിക്കണം. ഇത് നിയമപരമായ നടപടിയാണ്. ഓഹരി കൈമാറ്റത്തിന് ശേഷം നിങ്ങൾ ഇത് ചെയ്യാറുണ്ടോ?',
 cap_en='Share transfers must be properly filed with the ROC using correct forms. Do you complete your filings on time?',
 cap_mg='Share transfer kazhinjal ROC filing cheyyendathu avasyamanu. Ningal ithu sradhikkunundo?')
