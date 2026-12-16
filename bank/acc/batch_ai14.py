# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd067', 'small_trader_acc', 'A', 'home', 'GSTR-3B സെയിൽസ്\nമാറ്റാൻ പറ്റുന്നില്ലേ?', [('A', 'wide', 'അരുണേ, GSTR-3B ഫയൽ ചെയ്യുമ്പോൾ സെയിൽസ് കണക്ക് മാറ്റാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, അത് എന്തുകൊണ്ടാണ് അങ്ങനെ വരുന്നത്?'), ('A', 'A', 'GSTR-1 കൊടുത്ത കണക്ക് 3B-യിൽ ഓട്ടോമാറ്റിക് ആയി ലോക്ക് ആകും.'), ('V', 'wide', 'മാറ്റങ്ങൾ വരുത്താൻ GSTR-1A വഴി സൗകര്യമുണ്ട്.')],
 'GSTR-1A ഉപയോഗിക്കൂ\nതെറ്റുകൾ തിരുത്തൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി പോർട്ടലിൽ GSTR-1 ലെ വിവരങ്ങൾ GSTR-3B യിൽ മാറ്റാൻ കഴിയില്ല. എന്തെങ്കിലും തിരുത്തലുകൾ ഉണ്ടെങ്കിൽ GSTR-1A വഴി ചെയ്യാൻ സാധിക്കും. നിങ്ങളുടെ ജി.എസ്.ടി റിട്ടേണുകൾ കൃത്യമാണോ?',
 cap_en='Sales figures in GSTR-3B are locked based on GSTR-1. Any corrections need to be made through GSTR-1A before filing 3B. Are your GST returns accurate?',
 cap_mg='GSTR-1-ലെ sales figures 3B-യിൽ lock ആകും. Correct ചെയ്യാൻ GSTR-1A use ചെയ്യാം. GST returns കൃത്യമാണോ?')

duo('acd069', 'notice_holder', 'A', 'rooftop', 'പഴയ ജി.എസ്.ടി റിട്ടേൺ\nബ്ലോക്ക് ആകുമോ?', [('A', 'wide', 'ശ്യാമേ, ജി.എസ്.ടി പോർട്ടൽ മൂന്ന് വർഷം പഴക്കമുള്ള റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'V', 'ആര്യേ, പഴയ റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ കഴിയില്ലേ?'), ('A', 'A', 'തീയതി കഴിഞ്ഞ് മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ അനുവദിക്കില്ല.'), ('V', 'wide', 'കുടിശ്ശികയുള്ള റിട്ടേണുകൾ ഉടൻ പൂർത്തിയാക്കൂ.')],
 'പഴയ റിട്ടേൺ വൈകിക്കരുത്\nഉടൻ ഫയൽ ചെയ്യൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി റിട്ടേണുകൾ മൂന്ന് വർഷത്തിൽ കൂടുതൽ വൈകിയാൽ പോർട്ടൽ വഴി സമർപ്പിക്കാൻ കഴിയില്ല. പഴയ കുടിശ്ശികകൾ ഉടൻ തീർപ്പാക്കുക. നിങ്ങളുടെ ജി.എസ്.ടി റിട്ടേണുകൾ കുടിശ്ശികയുണ്ടോ?',
 cap_en='GST portal blocks returns that are delayed beyond 3 years from their due date. File your pending returns before it is too late. Do you have pending GST filings?',
 cap_mg='3 years കവിഞ്ഞാൽ GST portal return block ചെയ്യും. Pending returns complete ചെയ്തിട്ടുണ്ടോ?')

duo('acd070', 'freelancer_itr', 'A', 'classroom', 'ഫ്രീലാൻസർമാർക്ക്\nടാക്സ് ലളിതമാക്കാം', [('A', 'wide', 'ആദർശേ, പ്രിസംപ്റ്റീവ് ടാക്സേഷൻ വഴി ഫ്രീലാൻസർമാർക്ക് ബുക്ക്സ് ഓഫ് അക്കൗണ്ട്സ് ലളിതമാക്കാം.'), ('V', 'V', 'നിമ്മീ, എല്ലാ പ്രൊഫഷണലുകൾക്കും ഇത് കിട്ടുമോ?'), ('A', 'A', 'നിശ്ചിത ഉപാധികൾക്ക് വിധേയമായി ഇതിന്റെ ആനുകൂല്യം ലഭിക്കും.'), ('V', 'wide', 'അക്കൗണ്ട്സ് കൃത്യമാക്കി ഐ.ടി.ആർ സമർപ്പിക്കൂ.')],
 'പ്രിസംപ്റ്റീവ് ടാക്സ്\nഐ.ടി.ആർ ലളിതമാക്കൂ', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസർമാർക്കും പ്രൊഫഷണലുകൾക്കും നിശ്ചിത ഉപാധികളോടെ പ്രിസംപ്റ്റീവ് ടാക്സേഷൻ തിരഞ്ഞെടുക്കാം. ഇത് അക്കൗണ്ടിംഗ് രീതികൾ ലളിതമാക്കാൻ സഹായിക്കും. നിങ്ങൾ ITR ഫയൽ ചെയ്തുവോ?',
 cap_en='Presumptive taxation allows professionals and freelancers to simplify their tax compliance under certain conditions. Have you evaluated your eligibility for this scheme?',
 cap_mg='Freelancers-ന് presumptive taxation വഴി ITR simplified ആക്കാം. നിങ്ങളും ITR file ചെയ്യാറുണ്ടോ?')

duo('act071', 'small_trader_acc', 'B', 'beach', '3 കാര്യം:\nGST റിട്ടേൺ ചെയ്യുമ്പോൾ', [('A', 'wide', 'നിഖിലേ, ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ദിവ്യേ, ആദ്യത്തെ കാര്യം എന്താണ്?'), ('A', 'A', 'സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൊടുക്കണം, GSTR-1A വഴി തെറ്റ് തിരുത്തണം.'), ('V', 'wide', 'മൂന്ന് വർഷം വൈകിയാൽ റിട്ടേൺ ബ്ലോക്ക് ആകുമെന്നും ഓർക്കുക.')],
 'ജി.എസ്.ടി റിട്ടേൺ\nകൃത്യമായി ഫയൽ ചെയ്യൂ', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ ചെയ്യുമ്പോൾ അറിയേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. നിൽ റിട്ടേൺ, തിരുത്തലുകൾ, മൂന്ന് വർഷത്തെ പരിധി എന്നിവ ശ്രദ്ധിക്കുക. നിങ്ങളുടെ ജി.എസ്.ടി അക്കൗണ്ട്സ് കൃത്യമാണോ?',
 cap_en='3 essential GST return rules: nil returns, GSTR-1A corrections, and the 3-year filing restriction. Are your business accounts compliant?',
 cap_mg='GST return ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ അറിയണം. നിങ്ങളുടെ GST compliance കൃത്യമാണോ?')
