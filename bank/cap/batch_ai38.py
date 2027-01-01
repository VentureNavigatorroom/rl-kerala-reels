# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd291', 'founder_split', 'A', 'office', 'ഷെയർ സർട്ടിഫിക്കറ്റ് ഇല്ലെങ്കിൽ പണി\nകിട്ടും', [('A', 'wide', 'രാഹുലേ, ആർക്കൊക്കെ എത്ര ഷെയർ ഉണ്ടെന്ന് കമ്പനിയുടെ രേഖകളിൽ കാണണം.'), ('V', 'V', 'നേഹ, എക്സൽ ഷീറ്റിൽ എഴുതിയാൽ പോരെ?'), ('A', 'A', 'രജിസ്റ്ററും സർട്ടിഫിക്കറ്റും ROC ഫയലിംഗും തമ്മിൽ ഒത്തുപോകണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ ഇല്ലെങ്കിൽ നിക്ഷേപകർ വഴിമാറും.')],
 'രേഖകൾ കൃത്യമായി സൂക്ഷിക്കുക\nഇല്ലെങ്കിൽ പ്രശ്നം ഉറപ്പ്', topics.CTAS['cap'][1], theme='crm',
 cap_ml='കമ്പനിയുടെ ഷെയർ രേഖകൾ കൃത്യമായി സൂക്ഷിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. കമ്പനിയുടെ ഔദ്യോഗിക രേഖകളും ക്യാപ് ടേബിളും ഒത്തുപോകേണ്ടത് എന്ത്കൊണ്ട് പ്രധാനമാണ്? ക്യാപ് ടേബിൾ കൃത്യമാണോ എന്ന് പരിശോധിക്കാൻ ഏത് രേഖകളാണ് നോക്കേണ്ടത്?',
 cap_en='Learn how to maintain company share records properly. Why is it important for official records and the cap table to match? Which documents are checked to verify the cap table?',
 cap_mg='Kampaniyude share rekhaikal kshthiyamay sookshikkendathu enganeyennu nokkam. Kampaniyude audyogika rekhakalum cap tableum othupokendathu enthukondu pradhanamanu? Cap table kshthiyamanenno parishodhikkan ethu rekhakalanu nokkendathu?')

duo('ctd294', 'share_transfer', 'A', 'classroom', 'ഷെയർ കൈമാറ്റം ചെയ്താൽ മാത്രം പോരാ', [('A', 'wide', 'ആദർശേ, ഓഹരികൾ കൈമാറിയ ശേഷം അടുത്ത പടി എന്താണ്?'), ('V', 'V', 'നിമ്മീ, രജിസ്റ്ററിൽ മാറ്റങ്ങൾ ചേർത്താൽ മതിയോ?'), ('A', 'A', 'ROC ഓഫീസിൽ കൃത്യമായ ഫോം നൽകണം.'), ('V', 'wide', 'വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.')],
 'നടപടിക്രമങ്ങൾ പൂർത്തിയാക്കുക\nപിഴവുകൾ ഒഴിവാക്കുക', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ഷെയർ കൈമാറ്റം നടത്തുമ്പോൾ ചെയ്യേണ്ട ROC ഫയലിംഗുകൾ എന്തൊക്കെയാണ്? രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ വിവരങ്ങൾ എങ്ങനെ അപ്ഡേറ്റ് ചെയ്യാം? ഈ കാര്യങ്ങളിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?',
 cap_en='What are the ROC filings needed when transferring shares? How do you update information in the register of members? What should you look out for in these matters?',
 cap_mg='Share kaimattam nadathumbol cheyyenda ROC filingukal enthokkanu? Register of membersil vivarangal engane update cheyyam? Ee karyangalil enthokke shraddhikkanam?')
