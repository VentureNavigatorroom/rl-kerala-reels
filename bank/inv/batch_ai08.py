# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd096', 'family_money', 'B', 'home', 'വീട്ടിൽ നിന്ന് പണം വാങ്ങി.\nഇനി എന്ത് വേണം?', [('A', 'wide', 'അരുണേ, അച്ഛൻ തന്ന പണത്തിന് ഷെയർ എഴുതി കൊടുക്കണം.'), ('V', 'V', 'സ്നേഹേ, കുടുംബം അല്ലേ, പിന്നെന്തിനാണ് പേപ്പറുകൾ?'), ('A', 'A', 'സുഹൃത്തുക്കളിൽ നിന്നും കുടുംബത്തിൽ നിന്നും വാങ്ങിയാലും കരാറും ഓഹരിയും വേണം.'), ('V', 'wide', 'നിയമപരമായി എല്ലാ നിക്ഷേപവും ഒരേപോലെയാണ്.')],
 'കുടുംബത്തിന്റെ പണവും\nകരാർ വേണം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങിയാലും കൃത്യമായ കരാറും ഓഹരിയും വേണം.',
 cap_en='Money from friends and family is still an investment requiring proper documents.',
 cap_mg='Family moneyum investment thanne, agreements and shares venam.')

duo('vd097', 'angel', 'A', 'library', 'ടേം ഷീറ്റ് ഒപ്പിട്ടു.\nഇനിയെന്ത് ചെയ്യണം?', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്ററുമായി ടേം ഷീറ്റിൽ ഒപ്പിട്ടു കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ഫൈനൽ ഡോക്യുമെന്റ് ആണോ?'), ('A', 'A', 'അല്ല, അത് കഴിഞ്ഞു ഷെയർ സബ്സ്ക്രിപ്ഷൻ കരാർ വരണം.'), ('V', 'wide', 'തുടർന്ന് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷൻ ഭേദഗതി ചെയ്യണം.')],
 'ടേം ഷീറ്റിന് ശേഷം\nകരാറുകൾ വരുന്നു', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ടേം ഷീറ്റിന് ശേഷം ഷെയർ സബ്സ്ക്രിപ്ഷൻ കരാറും ഷെയർഹോൾഡേഴ്സ് കരാറുമാണ് വരുന്നത്.',
 cap_en='After the term sheet comes the share subscription and shareholders agreements.',
 cap_mg='Term sheet kazhinju SSA and SHA varanam.')

duo('vd098', 'cofounder_split', 'B', 'metro', 'ഷെയർഹോൾഡേഴ്സ് കരാർ ഒപ്പിട്ടു.\nപക്ഷേ കമ്പനി ബാധകമാണോ?', [('A', 'wide', 'കിരണേ, കരാറിൽ എല്ലാ വ്യവസ്ഥകളും എഴുതി വെച്ചിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'അത് ആർട്ടിക്കിൾസിൽ എഴുതി ചേർത്തില്ലെങ്കിൽ കമ്പനിക്ക് ബാധകമല്ല.'), ('V', 'wide', 'നിയമപരമായ മാറ്റങ്ങൾ കൃത്യമായി വരുത്തണം.')],
 'കരാർ നിയമമാകാൻ\nആർട്ടിക്കിൾസ് മാറണം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='കരാറിലെ വ്യവസ്ഥകൾ കമ്പനിക്ക് ബാധകമാകണമെങ്കിൽ അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതണം.',
 cap_en='Shareholder rights bind the company only if written into the Articles of Association.',
 cap_mg='Rights bind cheyyanamel articles of associationil ezhuthanam.')

duo('vd099', 'founder_raising', 'B', 'gym', 'പണം അക്കൗണ്ടിൽ വന്നു.\nപിഎഎസ്-ത്രീ മറക്കരുത്!', [('A', 'wide', 'ജസ്റ്റിനേ, നിക്ഷേപകന്റെ പണം കമ്പനി അക്കൗണ്ടിൽ എത്തി.'), ('V', 'V', 'റിയാ, ഉടൻ തന്നെ ആ തുക എടുത്തു ചെലവാക്കാമോ?'), ('A', 'A', 'ഇല്ല, പിഎഎസ്-ത്രീ ഫയൽ ചെയ്യുന്നത് വരെ തൊടാൻ പാടില്ല.'), ('V', 'wide', 'പത്ത് ദിവസത്തിനകം കൃത്യമായി ഫയൽ ചെയ്യണം.')],
 'രേഖകൾ തീരും മുമ്പ്\nപണം തൊടരുത്', topics.CTAS['inv'][1], theme='new',
 cap_ml='നിക്ഷേപ തുക ലഭിച്ചാൽ പിഎഎസ്-ത്രീ ഫയൽ ചെയ്യുന്നത് വരെ ആ പണം ഉപയോഗിക്കാൻ പാടില്ല.',
 cap_en='Money received from private placement cannot be used until PAS-3 is filed.',
 cap_mg='PAS-3 file cheyyum vare investment money use cheyyaruth.')

