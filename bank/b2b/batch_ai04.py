# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd040', 'collab_deal', 'B', 'library', 'ലാഭം പകുതി എന്ന് പറഞ്ഞാൽ പോരാ!', [('A', 'wide', 'അനൂപേ, രണ്ട് പേർ ചേർന്ന് പുതിയ ബിസിനസ് തുടങ്ങുകയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലാഭം എങ്ങനെ വീതിക്കുമെന്ന് ആലോചിച്ചോ?'), ('A', 'A', 'ആര് എത്ര മുടക്കി എന്ന് കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'കണക്കിൽ വ്യക്തത ഇല്ലെങ്കിൽ തർക്കം ഉറപ്പാണ്.')],
 'കണക്കുകൾ കൃത്യം\nബന്ധങ്ങളും സുരക്ഷിതം', topics.CTAS['b2b'][1], theme='faq',
 cap_ml='കൂട്ടായ ബിസിനസ് സംരംഭങ്ങളിൽ ലാഭവും ചെലവും എങ്ങനെ പങ്കിടണം എന്ന് മുൻകൂട്ടി തീരുമാനിക്കണം.',
 cap_en='Partnership profits and costs must be clearly defined beforehand.',
 cap_mg='കൂട്ടായ ബിസിനസ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം എന്താണ്?')

duo('bzd042', 'distributor_deal', 'B', 'office', 'കേരളം മുഴുവൻ വിൽക്കാൻ അവകാശം നൽകിയോ?', [('A', 'wide', 'രാഹുലേ, ഡിസ്ട്രിബ്യൂട്ടർ വലിയ വാഗ്ദാനങ്ങൾ നൽകുന്നുണ്ട്.'), ('V', 'V', 'നേഹ, എക്സ്\u200cക്ലൂസീവ് അധികാരം നൽകും മുൻപ് ആലോചിക്കൂ.'), ('A', 'A', 'സമയം വെച്ചുള്ള കരാർ ഉണ്ടാക്കാൻ മറക്കരുത്.'), ('V', 'wide', 'വ്യാപാരം വളരാൻ വ്യക്തത വളരെ അത്യാവശ്യമാണ്.')],
 'കരാറുകൾ കർശനമാക്കുക\nനഷ്ടം ഒഴിവാക്കുക', topics.CTAS['b2b'][1], theme='crm',
 cap_ml='ഡിസ്ട്രിബ്യൂഷൻ കരാറുകൾ ഒപ്പിടും മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Important points to consider before signing distribution contracts.',
 cap_mg='ഡിസ്ട്രിബ്യൂഷൻ ഡീൽ ഉറപ്പിക്കും മുൻപ് ഇത് അറിഞ്ഞിരിക്കൂ.')
