# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd180', 'pre_round', 'B', 'office', 'കമ്പനിയുടെ ഷെയർ ഉടമകൾ ആരൊക്കെ?', [('A', 'wide', 'രാഹുലേ, ക്യാപ് ടേബിളിൽ ആർക്കൊക്കെ എത്ര ഓഹരിയുണ്ട് എന്ന് വ്യക്തമാണ്.'), ('V', 'V', 'നേഹ, ഇത് കമ്പനിയുടെ രേഖകളുമായി ഒത്തുപോകേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഷെയർ സർട്ടിഫിക്കറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഇത് ഉറപ്പാക്കണം.'), ('V', 'wide', 'ഓരോ റൗണ്ടിനും ശേഷം ഈ കണക്കുകൾ മാറാം.')],
 'കൃത്യമായ കണക്കുകൾ\nവ്യക്തത നൽകും', topics.CTAS['cap'][0], theme='crm',
 cap_ml='കമ്പനിയുടെ ക്യാപ് ടേബിൾ കൃത്യമായി സൂക്ഷിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. നിങ്ങളുടെ കമ്പനിയിൽ ഇത് പരിശോധിക്കാറുണ്ടോ?',
 cap_en='Check how to maintain your company cap table accurately. Do you check this in your company?',
 cap_mg='Kampaniyude cap table krithyamayi sookshikendathu enganeyennu noku. Ningalude kampaniyil ithu parishodhikarundo?')

duo('ctd185', 'pre_round', 'A', 'office', 'വാക്കുകൊണ്ട് ഷെയർ കൊടുത്താൽ\nനടക്കുമോ?', [('A', 'wide', 'രാഹുലേ, തുടക്കത്തിൽ സഹായിച്ചവർക്ക് വാക്കാൽ ഓഹരി നൽകാമെന്ന് പറയാറുണ്ട്.'), ('V', 'V', 'നേഹ, എന്നാൽ ഇത് രേഖകളിൽ കൃത്യമായി വരണമെന്നില്ല.'), ('A', 'A', 'ഇത്തരം വാഗ്ദാനങ്ങൾ കൃത്യമായ രേഖകളാക്കി മാറ്റണം.'), ('V', 'wide', 'അനുമതികളോടെ മാത്രമേ ഓഹരികൾ നൽകാവൂ.')],
 'വാക്കുകൾ അല്ല\nരേഖകളാണ് പ്രധാനം', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend starting a new business.',
 cap_mg='Ee reel puthiya business thudanguna ningalude suhruthinu ayachu kodukoo.')

desk('ctk004', 'demat_due', 'A', 'ഡീമാറ്റ് നിർബന്ധമോ?\nകാര്യങ്ങൾ അറിയുക', [('W', 'wide', 'സത്യം പറ, പ്രൈവറ്റ് കമ്പനിയുടെ ഡീമാറ്റ് ചെയ്യൽ നിർബന്ധമാണോ?'), ('K', 'react:mouth', 'അതെ, പക്ഷേ സ്മാൾ കമ്പനികൾക്ക് ഇതിൽ ഇളവുണ്ട്.'), ('W', 'close', 'ഹേമ എങ്ങനെയാണ് ഡീമാറ്റ് മാറ്റം പൂർത്തിയാക്കിയത്?'), ('K', 'panel:office', 'അവൾ പുതിയ ഓഹരി ഇറക്കുന്നതിന് മുൻപ് പ്രൊമോട്ടർ ഓഹരികൾ ഡീമാറ്റാക്കി.'), ('K', 'panel:docs', 'സെക്യൂരിറ്റികൾ ഡീമാറ്റ് രൂപത്തിൽ മാത്രം നൽകാനാണ് നിർദ്ദേശം.'), ('W', 'think:calendar', 'ഇത് ചെയ്യാൻ സമയം ഇനിയും ഉണ്ടോ?'), ('K', 'panel:tick', 'തീയതി നീട്ടി നൽകിയിട്ടുണ്ട്. എങ്കിലും മുൻകൂട്ടി ചെയ്യുന്നത് നല്ലതാണ്.'), ('W', 'gag:papers', 'പേപ്പറുകൾ എല്ലാം മാറ്റേണ്ടി വരുമോ ഇനിയും?'), ('K', 'react:smile', 'ഡിജിറ്റൽ ആക്കിയാൽ ഓഹരി കൈമാറ്റം എളുപ്പമാകും.'), ('W', 'close', 'ഇക്കാര്യം വ്യക്തമാക്കി തന്നതിന് നന്ദി.')],
 'ഡീമാറ്റ് നിർബന്ധം\nരേഖകൾ സൂക്ഷിക്കുക', topics.CTAS['cap'][0], example='ഹേമ', theme='faq', opener='laptop',
 cap_ml='പ്രൈവറ്റ് കമ്പനികളിൽ ഡീമാറ്റ് നിർബന്ധമാക്കുന്ന ചട്ടങ്ങളെ കുറിച്ച് മനസിലാക്കൂ. സ്മാൾ കമ്പനികൾക്ക് ഇളവുകൾ ലഭ്യമാണ്. വ്യക്തതയ്ക്കായി നിയമങ്ങൾ വായിക്കൂ.',
 cap_en='Understand demat rules for private companies under MCA. Small companies enjoy exemptions under the guidelines.',
 cap_mg='ഡീമാറ്റ് സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?')

