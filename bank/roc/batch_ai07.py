# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd059', 'late_filer', 'B', 'office', 'ഒരു ദിവസം വൈകിയാൽ നൂറ് ലേറ്റ് ഫീ!', [('A', 'wide', 'രാഹുലേ, AOC-4 വൈകി, അപ്പൊ ചെറിയൊരു ലേറ്റ് ഫീ അടച്ചാൽ പോരെ?'), ('V', 'V', 'നേഹ, ഇല്ല, ഒരു ദിവസം 100 വച്ച് പരിധിയില്ലാതെ ലേറ്റ് ഫീ കൂടും!'), ('A', 'A', 'MGT-7 വൈകിയാലും ദിവസം 100 വച്ച് വേറെയും വരും.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഫയൽ ചെയ്തില്ലെങ്കിൽ പോക്കറ്റ് കാലിയാകും.')],
 'ഡ്യൂ ഡേറ്റ് മറക്കരുത്\nലേറ്റ് ഫീ ഒഴിവാക്കൂ', topics.CTAS['roc'][1], theme='crm',
 cap_ml='ROC ഫയലിംഗുകൾ വൈകുമ്പോൾ ഒരു ദിവസത്തിന് 100 വച്ചാണ് ലേറ്റ് ഫീ വരുന്നത്. ഇതിന് അപ്പർ ലിമിറ്റ് ഇല്ല. നിങ്ങളുടെ ഫയലിംഗ് ഡ്യൂ ഡേറ്റുകൾ അറിയണമെന്നുണ്ടോ?',
 cap_en='ROC compliance forms carry a late fee of 100 per day with no upper limit. AOC-4 and MGT-7 delays can get expensive fast. Need help with compliance schedules?',
 cap_mg='ROC compliance forms vaikukayaneghil divasam 100 vach late fee varum. Upper limit illa. Ningalude filings time-il cheyyaarundo?')

duo('rct064', 'new_company_roc', 'A', 'gym', '3 കാര്യങ്ങൾ: ROC ഫയലിംഗ് സമയം അറിയാം', [('A', 'wide', 'ജസ്റ്റിനേ, സെപ്റ്റംബർ 30-ന് മുമ്പ് AGM നടത്തണം, DIR-3 KYC-യും കഴിയണം.'), ('V', 'V', 'റിയാ, AGM കഴിഞ്ഞാൽ 30 ദിവസത്തിനുള്ളിൽ AOC-4 സമർപ്പിക്കണം.'), ('A', 'A', 'അതിന് ശേഷം 60 ദിവസത്തിനുള്ളിൽ MGT-7 ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഈ തീയതികൾ ഓർത്തു വച്ചാൽ പിഴകൾ ഇല്ലാതെ മുന്നോട്ട് പോകാം.')],
 'ഡ്യൂ ഡേറ്റുകൾ അറിയൂ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['roc'][0], theme='tip',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾ സെപ്റ്റംബർ 30-നകം AGM-ഉം KYC-യും തികയ്ക്കണം. അതിനുശേഷം AOC-4, MGT-7 എന്നിവ കൃത്യ സമയത്ത് നൽകണം. നിങ്ങളുടെ ഫയലിംഗ് തീയതികൾ പരിശോധിച്ചോ?',
 cap_en='Keep track of AGM by 30 Sept, AOC-4 within 30 days, and MGT-7 within 60 days to avoid huge daily late fees. Are your annual returns planned properly?',
 cap_mg='September 30-n mumb AGM, 30 divasathinullil AOC-4, 60 divasathinullil MGT-7. Ee dates ariyamo?')

