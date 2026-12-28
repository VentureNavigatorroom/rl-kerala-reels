# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd119', 'small_trader_acc', 'B', 'library', 'ബില്ലുകൾ സൂക്ഷിച്ചില്ലെങ്കിൽ\nപരിശോധനയിൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'അനൂപേ, എല്ലാ ചെറിയ ബില്ലുകളും അക്കൗണ്ടിൽ ചേർക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, കടയിലെ എല്ലാ വരവും ചെലവും കണക്കിൽ വേണം.'), ('A', 'A', 'ഓരോ രസീതും ബുക്കിൽ കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ പരിശോധന എളുപ്പമാക്കും.')],
 'എല്ലാ രസീതുകളും സൂക്ഷിക്കുക\nവ്യക്തത ഉറപ്പാക്കുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കടയിലെ എല്ലാ വരവുചെലവുകളും കണക്കിൽ കൃത്യമായി ചേർക്കണം.',
 cap_en='Every receipt and expense must be properly recorded in your accounts.',
 cap_mg='KADAYILE ELLA VARAVUM CHELAVUM KANAKKIL VERNAM.')

duo('acd122', 'notice_holder', 'A', 'metro', 'ജി.എസ്.ടി പോർട്ടൽ ബ്ലോക്ക് ആയാൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, മൂന്ന് വർഷം റിട്ടേൺ മുടങ്ങിയാൽ എന്ത് നടക്കും?'), ('V', 'V', 'അഞ്ജലീ, പോർട്ടൽ ആ കണക്ക് പൂർണ്ണമായി ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'കാലാവധി കഴിഞ്ഞാൽ പിന്നെ ഫയൽ ചെയ്യാൻ പറ്റില്ല.'), ('V', 'wide', 'കൃത്യസമയത്ത് എല്ലാ റിട്ടേണുകളും തീർക്കുക.')],
 'റിട്ടേണുകൾ മുടക്കാതിരിക്കുക\nപോർട്ടൽ ബ്ലോക്ക് തടയുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കാലാവധി കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ ബ്ലോക്ക് ആകാം.',
 cap_en='The GST portal can get blocked once the time limit is crossed.',
 cap_mg='KALAVADHI KAZHINJAL GST PORTAL BLOCK AKAM.')

duo('acd123', 'small_trader_acc', 'B', 'classroom', 'ജി.എസ്.ടി നിരക്കുകൾ എപ്പോൾ\nമാറിയെന്ന് അറിയാമോ?', [('A', 'wide', 'ആദർശേ, ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ പഴയ നിരക്കിലാണോ പ്രവർത്തിക്കുന്നത്?'), ('V', 'V', 'നിമ്മീ, നിരക്കുകളിൽ വന്ന മാറ്റങ്ങൾ പരിശോധിക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'പുതിയ നിരക്കുകൾ അനുസരിച്ച് ബില്ലുകൾ നൽകുക.'), ('V', 'wide', 'തെറ്റായ ബില്ലുകൾ പിന്നീട് വലിയ കുഴപ്പമാകും.')],
 'നിരക്കുകൾ പരിശോധിക്കുക\nബില്ലുകൾ പുതുക്കുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി നിരക്ക് മാറ്റങ്ങൾ ബില്ലിംഗിൽ ശ്രദ്ധിക്കുക.',
 cap_en='Pay attention to GST rate changes in your billing.',
 cap_mg='GST RATE MATANGAL BILLINGIL SHRADHIKKUKA.')

duo('acd124', 'nil_filer', 'A', 'office', 'കട പൂട്ടിയിട്ടും ജി.എസ്.ടി നമ്പർ\nനിലനിൽക്കുന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് നിർത്തിയിട്ടും നമ്പർ കാൻസൽ ചെയ്തില്ലേ?'), ('V', 'V', 'നേഹ, പ്രവർത്തിച്ചില്ലെങ്കിലും റിട്ടേൺ കൊടുക്കേണ്ടി വരും.'), ('A', 'A', 'നമ്പർ കൃത്യമായി സറেন্ডർ ചെയ്തില്ലെങ്കിൽ പണി കിട്ടും.'), ('V', 'wide', 'പ്രവർത്തനം നിർത്തിയാൽ ഉടൻ തന്നെ നടപടികൾ ചെയ്യുക.')],
 'സുഹൃത്തേ, ബിസിനസ്\nനിർത്തിയെങ്കിൽ ഈ വിവരം ഉടൻ\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസ് പൂട്ടിയാൽ ജി.എസ്.ടി നമ്പർ സറেন্ডർ ചെയ്യാൻ മറക്കരുത്. സുഹൃത്തേ, ബിസിനസ് നിർത്തിയെങ്കിൽ ഈ വിവരം ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='Do not forget to surrender the GST number if you close the business. Friend, if the business is closed, send this info immediately.',
 cap_mg='BUSINESS POOTIYAL GST NUMBER SURRENDER CHEYYUKANAM. SNEHITHARE, IVIDE AYAKKU.')

