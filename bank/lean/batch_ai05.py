# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd041', 'mvp_builder', 'B', 'office', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nഏറ്റവും വലിയ റിസ്ക്\nകണ്ടെത്തിയോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യം ആപ്പ് ഉണ്ടാക്കി വലിയ തുക മുടക്കരുത്.'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെയാണ് ഇത് പരിശോധിക്കേണ്ടത്?'), ('A', 'A', 'ആദ്യം കയ്യിൽ കിട്ടുന്ന ചെറിയ മാർഗ്ഗങ്ങൾ നോക്കൂ.'), ('V', 'wide', 'ചെലവ് കുറഞ്ഞ രീതിയിൽ ആദ്യം പരീക്ഷിക്കുക.')],
 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nറിസ്ക് പരിശോധിക്കുക', topics.CTAS['lean'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങും മുൻപ് വലിയ ആപ്പുകൾ നിർമ്മിക്കുന്നത് റിസ്കാണ്. ഏറ്റവും വലിയ സംശയം ആദ്യം ലളിതമായി ടെസ്റ്റ് ചെയ്യൂ.\nനിങ്ങളുടെ സംശയം എന്താണ്?',
 cap_en="Don't build the app first. Test your riskiest assumption cheaply before spending money.\nWhat is your biggest doubt?",
 cap_mg='App ഉണ്ടാക്കും മുൻപ് risk test ചെയ്യണം. പണം കളയാതെ ലളിതമായി തുടങ്ങൂ.\nஉங்கள் doubt എന്താണ്?')

duo('lnd042', 'preorder_test', 'A', 'library', 'പ്രീ-ഓർഡർ എടുത്തു.\nപക്ഷേ റിഫണ്ട് നിയമങ്ങൾ\nശ്രദ്ധിച്ചോ?', [('A', 'wide', 'അനൂപേ, മുൻകൂർ പണം വാങ്ങിയ ശേഷം സമയം തെറ്റിയാൽ പ്രശ്നമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിൽ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'വ്യക്തമായ റിഫണ്ട് നിബന്ധനകൾ നൽകുക.'), ('V', 'wide', 'കൃത്യമായ ഡെലിവറി തീയതിയും പറയുക.')],
 'വ്യക്തമായ നിബന്ധനകൾ\nഉപഭോക്താവിന് നൽകുക', topics.CTAS['lean'][0], theme='crm',
 cap_ml='മുൻകൂർ പണം വാങ്ങുമ്പോൾ കൃത്യമായ റിഫണ്ട് നിബന്ധനകളും ഡെലിവറി തീയതിയും നൽകേണ്ടത് അത്യാവശ്യമാണ്.\nഇതിൽ നിങ്ങൾക്ക് എന്ത് തോന്നുന്നു?',
 cap_en='Always provide clear refund terms and honest delivery dates when taking pre-orders.\nWhat do you think about this?',
 cap_mg='Pre-order എടുക്കുമ്പോൾ refund terms വളരെ പ്രധാനം ആണ്. Honest delivery date കൊടുക്കുക.\nஇதற்கு உங்கள் opinion என்ன?')

desk('lnk001', 'interview_mistake', 'A', 'കസ്റ്റമറോട് ചോദിക്കുമ്പോൾ\nരോഹിത് ചെയ്ത തെറ്റ് എന്താണ്?', [('W', 'wide', 'സത്യം പറ, കസ്റ്റമർ ഇത് വാങ്ങും എന്ന് പറഞ്ഞാൽ ഞാൻ വിശ്വസിക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ കസ്റ്റമറുടെ അഭിനന്ദനങ്ങൾ മാത്രം തെളിവായി എടുക്കരുത്.'), ('W', 'close', 'അവർ വാങ്ങുമെന്ന് പറഞ്ഞിട്ടും പിന്നെ എന്തിനാണ് സംശയം?'), ('K', 'panel:phone', 'രോഹിത് കസ്റ്റമറോട് മുൻപ് അവർ എന്താണ് ചെയ്തത് എന്ന് ചോദിച്ചു.'), ('K', 'panel:tick', 'കഴിഞ്ഞ കാലത്ത് അവർ ഇതിനായി എത്ര പണം നൽകി എന്ന് നോക്കുക.'), ('W', 'think:search', 'അപ്പോൾ അവർ വെറുതെ പുകഴ്ത്തിയത് കൊണ്ട് കാര്യമില്ലേ?'), ('K', 'panel:shield', 'അഭിനന്ദനങ്ങൾ യഥാർത്ഥ തെളിവല്ല, പണം നൽകുന്നതാണ് തെളിവ്.'), ('K', 'panel:scale', 'കഴിഞ്ഞ കാലത്തെ പെരുമാറ്റം മാത്രം അളക്കുക.'), ('W', 'gag:papers', 'ഇത്രയും നാൾ ഞാൻ ചോദിച്ച ചോദ്യങ്ങൾ വെറുതെയായിരുന്നോ!'), ('K', 'wide', 'സാരമില്ല, ഇനി മുതൽ ശരിയായ രീതിയിൽ ചോദിച്ചു നോക്കൂ.'), ('W', 'close', 'തീർച്ചയായും, ഞാൻ രീതി മാറ്റാം.')],
 'കഴിഞ്ഞ കാലം ചോദിക്കുക\nപണം നൽകുന്നത് നോക്കുക', topics.CTAS['lean'][1], example='രോഹിത്', theme='faq', opener='chat',
 cap_ml='കസ്റ്റമറുടെ അഭിനന്ദനങ്ങൾ വിശ്വസിക്കരുത്. മുൻപ് അവർ ഇതിനായി പണം നൽകിയിട്ടുണ്ടോ എന്ന് പരിശോധിക്കുക.',
 cap_en='Compliments are not evidence. Ask what customers did in the past and what they actually paid.',
 cap_mg='PIVOT എന്ന് കമന്റ് ചെയ്യൂ')

