# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd195', 'nil_filer', 'A', 'office', 'സെയിൽസ് ഇല്ലെങ്കിലും\nജി.എസ്.ടി റിട്ടേൺ\nനൽകേണ്ടതുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കടയിൽ ഈ മാസം സെയിൽസ് ഒന്നും നടന്നിട്ടില്ല.'), ('V', 'V', 'നേഹ, അപ്പോൾ പിന്നെ ജി.എസ്.ടി റിട്ടേൺ കൊടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നിർബന്ധമാണ്.'), ('V', 'wide', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ പിന്നീട് ബുദ്ധിമുട്ടാകും.')],
 'സെയിൽസ് ഇല്ലെങ്കിലും\nറിട്ടേൺ മുടക്കരുത്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ കൊടുക്കണം. ഇത് പലർക്കും അറിയാത്ത കാര്യമാണ്.',
 cap_en='Nil GST returns are mandatory even without sales. Do not miss them.',
 cap_mg='Sales illengilum GST return kodukkanam. Idhu marakkalle.')

duo('acd196', 'new_company_acc', 'A', 'library', 'കമ്പനി തുടങ്ങി,\nസെയിൽസ് ഇല്ലെങ്കിൽ\nറിട്ടേൺ വേണോ?', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു, ബിസിനസ് തുടങ്ങി.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ ഇതുവരെ വലിയ ഇടപാടുകൾ ഒന്നും നടന്നിട്ടില്ല.'), ('A', 'A', 'ഇടപാടുകൾ ഇല്ലെങ്കിലും നിശ്ചിത റിട്ടേണുകൾ നൽകണം.'), ('V', 'wide', 'തുടക്കം മുതൽ നിയമങ്ങൾ പാലിക്കുന്നത് നല്ലതാണ്.')],
 'തുടക്കത്തിലെ വീഴ്ചകൾ\nവലിയ പിഴയാകും', topics.CTAS['acc'][0], theme='new',
 cap_ml='കമ്പനി തുടങ്ങി ബിസിനസ് ഇല്ലെങ്കിലും ചെയ്യേണ്ട കാര്യങ്ങൾ.',
 cap_en='Even with zero sales, new companies must file returns.',
 cap_mg='Company thudangi business illengilum returns kodukkanam.')

desk('ack011', 'notice_holder', 'A', 'GST റിട്ടേൺ\nതെറ്റിയാൽ പൂട്ടുമോ?', [('W', 'wide', 'GST റിട്ടേൺ ഫയൽ ചെയ്യാതിരുന്നാൽ ഞാൻ സ്ഥാപനം പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ സെയിൽസ് ഇല്ലാെങ്കിലും നീ തന്നെ റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('W', 'close', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പിന്നെ എന്താണ് ചെയ്യുക?'), ('K', 'panel:calendar', 'അനൂപ് മൂന്ന് വർഷം കഴിഞ്ഞുള്ള റിട്ടേണുകൾ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും എന്ന് മനസ്സിലാക്കി.'), ('K', 'panel:laptop', 'GSTR-ത്രീ ബി സെയിൽസ് ഫിഗറുകൾ ജി.എസ്.ടി.ആർ-വണ്ണിൽ നിന്ന് ലോക്ക് ആകും എന്ന് അവൻ അറിഞ്ഞു.'), ('W', 'think:search', 'ഈ തീയതികളും പിഴയും ഒക്കെ ഞാൻ എങ്ങനെ കൃത്യമായി അറിയും?'), ('K', 'panel:phone', 'നിന്റെ കണക്കുകളും തീയതികളും പോർട്ടൽ വഴി കൃത്യമായി പരിശോധിക്കുക.'), ('K', 'panel:tick', 'ജി.എസ്.ടി.ആർ-വണ്ണിലെ തെറ്റുകൾ ത്രീ ബിക്ക് മുൻപ് തിരുത്തണം.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ വലിയ പണികിട്ടും.'), ('K', 'wide', 'കൃത്യസമയത്ത് റിട്ടേണുകൾ ഫയൽ ചെയ്താൽ ആശ്വാസം കണ്ടെത്താം.'), ('W', 'close', 'ശരി, ഇനി എല്ലാം കൃത്യമായി നോക്കാം.')],
 'GST റിട്ടേണുകൾ\nകൃത്യമായി ഫയൽ ചെയ്യുക.', topics.CTAS['acc'][1], example='അനൂപ്', theme='faq', opener='notice',
 cap_ml='GST റിട്ടേണുകളും സെയിൽസ് ഫിഗറുകളും സമയബന്ധിതമായി ഫയൽ ചെയ്യേണ്ടത് വളരെ പ്രധാനമാണ്. ബിസിനസ് അക്കൗണ്ട്സ് സൂക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Filing your GST returns on time and locking sales figures correctly helps you avoid portal blocks.',
 cap_mg='Keep your GST compliance updated to prevent issues with your business portal.')

