# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd045', 'freelancer_itr', 'B', 'metro', 'വൈകിയാൽ ഐ.ടി.ആർ ലേറ്റ് ഫീ എത്ര?', [('A', 'wide', 'കിരണേ, വരുമാനം കുറവല്ലേ, ലേറ്റ് ഫീ വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഐ.ടി.ആർ വൈകിയാൽ പിഴ നൽകേണ്ടി വരും.'), ('A', 'A', 'വരുമാനത്തിന്റെ അടിസ്ഥാനത്തിൽ തുക മാറും.'), ('V', 'wide', 'സമയത്ത് തന്നെ റിട്ടേൺ ഫയൽ ചെയ്യുക.')],
 'വൈകാതെ ഫയൽ ചെയ്യൂ\nപിഴ ഒഴിവാക്കാം', topics.CTAS['acc'][0], theme='crm',
 cap_ml='ഐ.ടി.ആർ വൈകിയാൽ വരുന്ന ലേറ്റ് ഫീയെക്കുറിച്ച് അറിയാൻ ഐടിആർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Late fees apply for delayed ITR filing. Comment ITR to know the slab details.',
 cap_mg='ITR vaikiyal varunna late fee-yeക്കുറിച്ച് ariyan ITR enn comment cheyoo.')

duo('acd046', 'new_company_acc', 'A', 'classroom', 'പുതിയ ഇൻകം ടാക്സ് ആക്ട് അറിഞ്ഞോ?', [('A', 'wide', 'ആദർശേ, പഴയ സെക്ഷൻ നമ്പർ വെച്ച് നോക്കി.'), ('V', 'V', 'നിമ്മീ, ഇനി ആ നമ്പർ കിട്ടുന്നില്ലല്ലോ?'), ('A', 'A', 'പുതിയ നിയമപ്രകാരം സെക്ഷനുകൾ മാറി.'), ('V', 'wide', 'പുതിയ നിയമങ്ങൾ അറിഞ്ഞു മാത്രം ചെയ്യുക.')],
 'നിയമങ്ങൾ മനസ്സിലാക്കൂ\nസുരക്ഷിതരാകൂ', topics.CTAS['acc'][0], theme='faq',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങളെക്കുറിച്ചുള്ള വിവരങ്ങൾക്ക് ഐടിആർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The new Income-tax Act brings changes. Comment ITR to get guidance.',
 cap_mg='Puthiya income tax niyamangalekkurichulla vivarangalkku ITR enn comment cheyoo.')

desk('ack001', 'nil_filer', 'A', 'സത്യം പറ, റിട്ടേൺ\nനൽകിയില്ലെങ്കിൽ പൂട്ടുമോ?', [('W', 'wide', 'സത്യം പറ, സെയിൽസ് ഇല്ലെങ്കിലും റിട്ടേൺ നൽകിയില്ലെങ്കിൽ ബിസിനസ് പൂട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ നിമ്മിയെപ്പോലെ സെയിൽസ് ഇല്ലെങ്കിലും ഫയൽ ചെയ്യണം.'), ('W', 'close', 'കച്ചവടം നടക്കാത്ത മാസവും വെറുതെ റിട്ടേൺ അയക്കണമെന്നോ?'), ('K', 'panel:docs', 'അതെ, ജി.എസ്.ടിയിൽ സെയിൽസ് ഒന്നുമില്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകണം.'), ('K', 'panel:calendar', 'ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് മൂന്ന് വർഷം ആയാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('W', 'think:warning', 'അങ്ങനെ പഴകിയാൽ സിസ്റ്റം തന്നെ ലോക്ക് ചെയ്യുമോ?'), ('K', 'panel:shield', 'കൃത്യമായ തീയതി അറിയാൻ നമ്മുടെ ടീമിനോട് ചോദിച്ചു ഉറപ്പാക്കുക.'), ('K', 'panel:approved', 'പോർട്ടൽ സമയം കഴിയുന്നതിന് മുൻപ് റിട്ടേൺ നൽകിയാൽ പേടിക്കേണ്ട.'), ('W', 'gag:papers', 'അയ്യോ, സമയം കഴിയുന്നതിന് മുൻപ് തന്നെ ഞാൻ എല്ലാം ചെയ്യാം!'), ('K', 'react:laugh', 'ഇപ്പോഴാണ് നിനക്ക് ശരിയായ ബോധം വന്നത്, ടെൻഷൻ കള.'), ('W', 'close', 'ഇനി മുതൽ കാര്യങ്ങൾ കൃത്യമായി ഓർത്ത് ചെയ്തോളാം.')],
 'നിൽ റിട്ടേൺ സമയം\nകൃത്യമായി ചെയ്യാം', topics.CTAS['acc'][1], example='നിമ്മി', theme='faq', opener='notice',
 cap_ml='വ്യാപാരത്തിൽ സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി നിൽ റിട്ടേൺ സമയത്ത് തന്നെ ഫയൽ ചെയ്യണം. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്കാകും. നിങ്ങൾ കൃത്യമായി നൽകുന്നുണ്ടോ?',
 cap_en='Nil GST returns must be filed on time even with zero sales. The portal blocks returns after three years from the due date. Are you filing on time?',
 cap_mg='സെയിൽസ് ഇല്ലെങ്കിൽ പിന്നെ എന്തിനാണ് റിട്ടേൺ ഫയൽ ചെയ്യുന്നത്?')

