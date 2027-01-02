# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ibd075', 'grant_hunt', 'A', 'library', 'അടൽ ഇൻകുബേഷൻ സെന്റർ ഗ്രാന്റ്', [('A', 'wide', 'അനൂപേ, സർക്കാർ ഗ്രാന്റ് നേരിട്ട് അക്കൗണ്ടിലേക്ക് വരുമെന്ന് കരുതി.'), ('V', 'V', 'ഗ്രീഷ്മേ, നേരിട്ട് കിട്ടില്ലെന്നോ? പിന്നെ ആർക്കാണ്?'), ('A', 'A', 'തുക കിട്ടുന്നത് സ്റ്റാർട്ടപ്പിനല്ല, ഇൻകുബേറ്ററിനാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സ്കീം വിവരങ്ങൾ അറിയാൻ\nനമ്പർ വിളിക്കൂ സുഹൃത്തേ', topics.CTAS['inc'][1], theme='faq',
 cap_ml='അടൽ ഇൻകുബേഷൻ സെന്റർ ഗ്രാന്റ് ആർക്കാണ് കിട്ടുന്നത്? ശരിയായ രീതി അറിയാം.',
 cap_en='Who actually gets the Atal Incubation Centre grant? Know the exact rule.',
 cap_mg='Atal incubation centre grant aarkkanu kittunnathu? Sariyaaya reethi ariyam.')

duo('ibd076', 'grant_received', 'B', 'home', 'ഗ്രാന്റ് കിട്ടിയാൽ എല്ലാം ചെയ്യാമോ?', [('A', 'wide', 'അരുണേ, കിട്ടിയ ഗ്രാന്റ് തുക മുഴുവൻ ശമ്പളത്തിനായി എടുത്തു.'), ('V', 'V', 'സ്നേഹേ, അത് അങ്ങനെ എടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ചിലവഴിക്കാൻ കർശന നിയമങ്ങളുണ്ട്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഗ്രാന്റ് റൂൾസ് അറിയാൻ\nനമ്പർ ഡയൽ ചെയ്യൂ ഇപ്പൊൾ', topics.CTAS['inc'][0], theme='crm',
 cap_ml='ഗ്രാന്റ് തുക എന്തിനൊക്കെ ഉപയോഗിക്കാം? തെറ്റുകൾ ഒഴിവാക്കാം.',
 cap_en='What can you use grant money for? Avoid common mistakes.',
 cap_mg='Grant thuka enthinokke upayogikkam? Thettukal ozhivaakkam.')

duo('ibd077', 'incubator_offer', 'B', 'metro', 'ഇൻകുബേറ്റർ കരാറിൽ ഇക്വിറ്റി', [('A', 'wide', 'കിരണേ, കരാറിൽ ഒപ്പിട്ട ശേഷം കണ്ടു ഇക്വിറ്റി ചോദിച്ചിരിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, നമ്മുടെ കമ്പനി ഷെയർ നൽകണോ?'), ('A', 'A', 'സേവനങ്ങൾക്ക് ചെറിയ ഇക്വിറ്റി എടുക്കാറുണ്ട്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കരാർ പരിശോധിക്കാൻ\nഞങ്ങളെ വിളിക്കൂ സുഹൃത്തേ', topics.CTAS['inc'][1], theme='faq',
 cap_ml='ഇൻകുബേറ്റർ കരാർ ഒപ്പിടും മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Things to check before signing an incubator agreement.',
 cap_mg='Incubator karar oppidum munpu shraddhikkenda karyangal.')
