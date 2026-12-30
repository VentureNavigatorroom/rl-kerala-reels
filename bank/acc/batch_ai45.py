# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd208', 'nil_filer', 'B', 'office', 'വിൽപന ഇല്ലെങ്കിലും GST റിട്ടേൺ\nകൊടുക്കണോ?\nഅത് മുടങ്ങിയാൽ പണി കിട്ടും!', [('A', 'wide', 'രാഹുലേ, വിൽപന ഇല്ലാത്ത മാസങ്ങളിലും ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('V', 'V', 'നേഹ, നിൽ റിട്ടേൺ ആണെങ്കിലും വൈകിയാൽ പിഴ വരും.'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'wide', 'റിട്ടേണുകൾ കൃത്യമായി നൽകി അക്കൗണ്ടുകൾ ക്ലീൻ ആയി സൂക്ഷിക്കുക.')],
 'മറവികൾക്ക് വലിയ വില\nനൽകേണ്ടി വരും', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകാൻ മറക്കരുത്. പോർട്ടൽ ബ്ലോക്ക് ചെയ്യാതിരിക്കാൻ സമയത്ത് ഫയൽ ചെയ്യൂ.\nഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Nil GST returns are mandatory even with no sales. File on time to avoid portal blocks.\nShare this with a friend who runs a business.',
 cap_mg='Vilpana illenkilum GST return nalkuka. Portal block avathirikkan samayathu file cheyyoo.\nEe vivaram business cheyyuna suhruthinu ayachu kodukkoo.')

duo('acd212', 'freelancer_itr', 'A', 'metro', 'ഫ്രീലാൻസ് ജോലിക്ക്\nവരുമാനം കിട്ടി.\nITR നൽകേണ്ടേ?', [('A', 'wide', 'കിരണേ, വ്യക്തിഗത വരുമാനമുള്ളവർ നികുതി റിട്ടേൺ നൽകേണ്ടതുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, കൃത്യസമയത്ത് ഐ.ടി.ആർ നൽകിയില്ലെങ്കിൽ പിഴ വരുമോ?'), ('A', 'A', 'വരുമാനത്തിന്റെ അടിസ്ഥാനത്തിൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിച്ചാൽ ഈ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'സമയത്തിന് ചെയ്യുന്നതാണ്\nഏറ്റവും നല്ല വഴി', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസ് വരുമാനത്തിന് ഇൻകം ടാക്സ് റിട്ടേൺ ഫയൽ ചെയ്യുന്നത് എങ്ങനെയെന്ന് അറിയുക.\nഈ വിവരം ഫ്രീലാൻസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Income tax return filing is essential for freelance earnings.\nShare this with a freelancer friend.',
 cap_mg='Freelance varumanathinu ITR file cheyyunnathu enganeyennu ariyanam.\nEe vivaram freelance cheyyuna suhruthinu ayachu kodukkoo.')

duo('acd213', 'small_trader_acc', 'A', 'library', 'പഴയ GST നിരക്കിൽ\nബില്ലിംഗ് നടത്തിയാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'അനൂപേ, വ്യാപാര സ്ഥാപനങ്ങളിൽ പഴയ നിരക്കിൽ ബില്ലുകൾ നൽകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, നിരക്ക് മാറിയത് അറിയാതെ ബിൽ അടിച്ചാൽ പണി കിട്ടുമോ?'), ('A', 'A', 'ജി.എസ്.ടി നിരക്കുകൾ മാറിയതനുസരിച്ച് സോഫ്റ്റ്\u200cവെയർ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'തെറ്റായ നിരക്കുകൾ നൽകുന്നത് വലിയ പിഴയ്ക്ക് കാരണമാകും.')],
 'മാറ്റങ്ങൾ അറിഞ്ഞില്ലെങ്കിൽ\nനഷ്ടം നിങ്ങള്\u200dക്ക്', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി നിരക്ക് മാറ്റങ്ങൾ അനുസരിച്ച് ബിസിനസ് ബില്ലിംഗ് മാറ്റുക.\nഈ വിവരം കട നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Update your billing software with the latest GST rates.\nShare this with a friend who runs a shop.',
 cap_mg='GST rate mattangal anusarichu billing maattuka.\nEe vivaram kada nadathunna suhruthinu ayachu kodukkoo.')
