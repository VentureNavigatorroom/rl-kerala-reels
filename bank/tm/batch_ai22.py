# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd118', 'food_brand', 'B', 'office', 'കമ്പനി പേര് കിട്ടി,\nബ്രാൻഡും സേഫ് ആണോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കമ്പനി പേര് MCA വഴി എടുത്തു.'), ('V', 'V', 'നേഹ, അപ്പൊ പിന്നെ ട്രേഡ്മാർക്ക് എന്തിനാ?'), ('A', 'A', 'കമ്പനി പേര് വേറെ, ട്രേഡ്മാർക്ക് വേറെയാ.'), ('V', 'wide', 'രണ്ടും വേറെ വേറെ രജിസ്റ്റർ ചെയ്യണം.')],
 'കമ്പനി പേര് മാത്രം\nപോര ബ്രാൻഡിന്.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം നിങ്ങളുടെ ബ്രാൻഡ് പേര് സുരക്ഷിതമാകില്ല. രണ്ടും രണ്ട് നിയമങ്ങൾക്ക് കീഴിലാണ് വരുന്നത്. ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ আলাদা ഫയൽ ചെയ്യണം. നിങ്ങളുടെ ബ്രാൻഡ് പേര് ആരെങ്കിലും ഇതിനകം രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Getting a company name approved does not protect your brand name. Both are registered separately under different laws. Have you checked if your brand name is already taken by someone else?',
 cap_mg='കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സേഫ് ആകില്ല. രണ്ടും വേറെ വേറെ ചെയ്യണം. നിങ്ങളുടെ ബ്രാൻഡ് പേര് ആരെങ്കിലും എടുത്തു കഴിഞ്ഞോ?')

duo('tmd122', 'food_brand', 'A', 'home', 'ജേണലിൽ വന്നാൽ പിന്നെ\nഎത്ര നാൾ കാക്കണം?', [('A', 'wide', 'അരുണേ, ഞങ്ങളുടെ പേര് ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇനി ആരെങ്കിലും എതിർക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ജേണൽ പ്രസിദ്ധീകരിച്ച് 4 മാസം സമയം ഉണ്ട്.'), ('V', 'wide', 'ഈ മാസങ്ങൾ കഴിഞ്ഞാൽ രജിസ്ട്രേഷൻ കിട്ടും.')],
 '4 മാസത്തെ സമയം\nവളരെ നിർണായകമാണ്.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പേര് പ്രസിദ്ധീകരിച്ചതിനു ശേഷം 4 മാസത്തിനുള്ളിൽ ആർക്കെങ്കിലും എതിർപ്പ് (ഓപ്പോസിഷൻ) അറിയിക്കാം. ഈ സമയം കഴിഞ്ഞ ശേഷമാണ് സർട്ടിഫിക്കറ്റിലേക്ക് കടക്കുന്നത്. നിങ്ങളുടെ പേര് ജേണലിൽ വന്നത് എപ്പോഴാണ്?',
 cap_en='Anyone can file an opposition within 4 months of the trademark journal publication. Registration moves forward after this period if there are no issues. When did your brand appear in the journal?',
 cap_mg='ജേണലിൽ വന്നാൽ 4 മാസം വരെ ആർക്കും എതിർപ്പ് പറയാൻ സമയം ഉണ്ട്. ഈ സമയം കഴിഞ്ഞാണ് അടുത്ത ഘട്ടം. നിങ്ങളുടെ അപേക്ഷ ഏത് സ്റ്റേജിലാണ്?')

duo('tmt123', 'copied_brand', 'B', 'metro', '3 കാര്യം:\nട്രേഡ്മാർക്ക് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'കിരണേ, ട്രേഡ്മാർക്ക് എടുക്കുന്നതിന് മുമ്പ് മൂന്ന് കാര്യം നോക്കണം.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യം നിലവിലുള്ള പേരുകൾ സെർച്ച് ചെയ്യണം.'), ('A', 'A', 'രണ്ടാമത് കറക്റ്റ് ആയ ക്ലാസ് തിരഞ്ഞെടുക്കണം.'), ('V', 'wide', 'മൂന്നാമത് ഒബ്ജക്ഷൻ വന്നാൽ മറുപടി കൊടുക്കാൻ തയ്യാറായിരിക്കണം.')],
 'മുൻകൂട്ടി അറിഞ്ഞാൽ\nതടസ്സങ്ങൾ ഒഴിവാക്കാം.', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക: നിലവിലുള്ള പേരുകൾ പരിശോധിക്കുക, കൃത്യമായ ക്ലാസ് തിരഞ്ഞെടുക്കുക, ഒബ്ജക്ഷൻ വന്നാൽ മറുപടി നൽകാൻ തയ്യാറായിരിക്കുക. നിങ്ങൾ ഇതിൽ ഏത് ഘട്ടത്തിലാണ് ഉള്ളത്?',
 cap_en='Keep these three things in mind before filing a trademark: check existing names, choose the correct class, and be ready to reply if an objection comes up. Which stage are you currently at?',
 cap_mg='ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കണം: പേര് സെർച്ച് ചെയ്യുക, കറക്റ്റ് ക്ലാസ് നോക്കുക, ഒബ്ജക്ഷൻ വന്നാൽ മറുപടി കൊടുക്കുക. നിങ്ങൾ എവിടെ എത്തി?')

duo('tmd124', 'd2c_brand', 'A', 'office', '10 വർഷം വാലിഡിറ്റി,\nപിന്നെ എന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് കിട്ടി, ഇനി ഇത് എക്കാലത്തും കിട്ടുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, 10 വർഷമാണ് ഇതിന്റെ കാലാവധി.'), ('A', 'A', 'കാലാവധി കഴിയുമ്പോൾ ഇത് പുതുക്കണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് പുതുക്കിയില്ലെങ്കിൽ പേര് നഷ്ടപ്പെടാം.')],
 'കാലാവധി കഴിയുമ്പോൾ\nപുതുക്കാൻ മറക്കരുത്.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന് 10 വർഷത്തെ കാലാവധിയാണുള്ളത്. അത് കഴിഞ്ഞാൽ കൃത്യമായി റിന്യൂ ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ ബ്രാൻഡ് പേരിന്റെ കാലാവധി എപ്പോഴാണ് തീരുന്നത് എന്ന് നോക്കിയിട്ടുണ്ടോ?',
 cap_en='Trademark registration is valid for 10 years and must be renewed thereafter. Have you checked when your current trademark validity expires?',
 cap_mg='ട്രേഡ്മാർക്ക് വാലിഡിറ്റി 10 വർഷമാണ്. അത് കഴിഞ്ഞാൽ റിന്യൂ ചെയ്യണം. നിങ്ങളുടെ ബ്രാൻഡ് പേര് എടുത്തത് എപ്പോഴാണ്?')


