# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd064', 'first_b2b_client', 'A', 'office', 'ആദ്യ B2B ഓർഡർ കിട്ടി,\nപക്ഷേ വാട്ട്\u200cസ്ആപ്പിലാണ് ഡീൽ!', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ കസ്റ്റമർ വാട്ട്\u200cസ്ആപ്പിൽ എല്ലാം പറഞ്ഞുറപ്പിച്ചു.'), ('V', 'V', 'നേഹ, വാട്ട്\u200cസ്ആപ്പ് ചാറ്റ് മാത്രം പോരേ ഡീൽ ഉറപ്പിക്കാൻ?'), ('A', 'A', 'അതല്ല, രേഖാമൂലമുള്ള ഒപ്പുവെച്ച കരാർ തീർച്ചയായും വേണം.'), ('V', 'wide', 'ചാറ്റ് മാത്രം മതിയെന്നുവെച്ചാൽ തർക്കങ്ങൾ വന്നാൽ കുടുങ്ങും.')],
 'വാട്ട്\u200cസ്ആപ്പ് ചാറ്റ് അല്ല,\nകരാർ ആണ് പ്രധാനം.', topics.CTAS['b2b'][0], theme='crm',
 cap_ml='ആദ്യ B2B ഓർഡർ വാട്ട്\u200cസ്ആപ്പിൽ മാത്രം ഒപ്പുവെക്കാറായോ? രേഖാമൂലമുള്ള കരാറിന്റെ പ്രാധാന്യമെന്തെന്ന് അറിയൂ. അഭിപ്രായങ്ങൾ താഴെ പങ്കുവെക്കൂ.',
 cap_en='Got your first B2B order over WhatsApp? Find out why written contracts matter more than chats. Comment your thoughts below.',
 cap_mg='Aadhya B2B order WhatsApp-il mathram oppuvekkaraayo? Rekha moolamulla kararinte pradhanyam ennu ariyoo. Abhiprayangal thazhe പങ്കുവെക്കൂ.')

duo('bzt067', 'distributor_deal', 'B', 'metro', '3 കാര്യം ഡിസ്ട്രിബ്യൂഷൻ\nനൽകും മുൻപ് നോക്കൂ!', [('A', 'wide', 'കിരണേ, കേരളം മുഴുവൻ ഡിസ്ട്രിബ്യൂഷൻ വേണമെന്ന് പുതിയ ആൾ ചോദിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, എക്സ്ക്ലൂസീവ് അധികാരം നൽകും മുൻപ് എന്തൊക്കെ പരിശോധിക്കണം?'), ('A', 'A', 'കാലാവധി, കുറഞ്ഞ വിൽപ്പന ലക്ഷ്യം, ഏരിയ എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'wide', 'ഉപാധികൾ ഇല്ലാതെ എക്സ്ക്ലൂസീവ് നൽകിയാൽ ബിസിനസ് സ്തംഭിക്കും.')],
 'എക്സ്ക്ലൂസീവ് നൽകും മുൻപ്\nവ്യക്തമായ ഉപാധികൾ വെക്കൂ.', topics.CTAS['b2b'][1], theme='tip',
 cap_ml='ഡിസ്ട്രിബ്യൂഷൻ നൽകും മുൻപ് ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കൃത്യമായ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Three things to check before giving out distribution rights. Comment below to know more.',
 cap_mg='Distribution nalkum munp shraddhikkenda moonu karyangal entakkanu? Krithyamaya vivarangalkayi thazhe comment cheyoo.')

duo('bzd069', 'collab_deal', 'A', 'classroom', 'ആദ്യ B2B കരാർ ഒപ്പിടുമ്പോൾ,\nഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ!', [('A', 'wide', 'ആദർശേ, പുതിയ ബിസിനസ് കൂട്ടായ്മ തുടങ്ങുമ്പോൾ എല്ലാവരും ചെയ്യുന്ന അബദ്ധം.'), ('V', 'V', 'നിമ്മീ, എല്ലാ കാര്യങ്ങളും വാക്കാൽ പറഞ്ഞുറപ്പിച്ച് പണി തുടങ്ങുന്നു.'), ('A', 'A', 'എന്നാൽ സ്കോപ്പും ഡെലിവറി തീയതിയും കരാറിൽ കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'അറിയില്ലെങ്കിൽ ഈ വിവരം ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ.')],
 'ബിസിനസ് കൂട്ടായ്മ തുടങ്ങുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ.', topics.CTAS['b2b'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Send this reel to your friend who is starting a new business. Share your thoughts below.',
 cap_mg='Puthiya business thudangunna ningalude suhruthinu ee reel ayachu kodukku. Ningalude abhiprayangal pankuvekuu.')

