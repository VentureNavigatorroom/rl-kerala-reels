# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzt070', 'collab_deal', 'A', 'rooftop', '3 കാര്യം: കൊളാബറേഷൻ ലാഭം വീതിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, ആര് എത്ര മുടക്കി എന്ന് വ്യക്തമാക്കണം.'), ('V', 'V', 'ആര്യേ, ഇൻവോയ്സ് ആര് ചെയ്യും എന്ന് എഴുതണം.'), ('A', 'A', 'ലാഭം എങ്ങനെ കണക്കാക്കുമെന്ന് ഉറപ്പിക്കുക.'), ('V', 'wide', 'എഴുത്ത് കരാറില്ലാതെ കൊളാബ് ചെയ്യരുത്.')],
 'കൊളാബ് കരാർ\nകൃത്യമായി എഴുതുക', topics.CTAS['b2b'][1], theme='tip',
 cap_ml='കൊളാബറേഷൻ ആരംഭിക്കും മുൻപ് നിക്ഷേപവും ലാഭവിഹിതവും കരാറിൽ എഴുതുക. MOU എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Write down investments and profit sharing before starting collaborations. Comment MOU.',
 cap_mg='Collaboration arambikkum munp nikshepavum labhavihithavum contractil ezhuthuka. Comment MOU.')

duo('bzd071', 'first_b2b_client', 'B', 'classroom', 'വാട്ട്സാപ്പിലെ സന്ദേശം മാത്രം\nകരാറാവില്ല', [('A', 'wide', 'ആദർശേ, ചാറ്റ് ചെയ്ത് ഡീൽ ഉറപ്പിച്ചു എന്ന് കരുതരുത്.'), ('V', 'V', 'നിമ്മീ, പിന്നീട് പണം തരാതിരുന്നാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ഒപ്പിട്ട രേഖയും നിബന്ധനകളും വേണം.'), ('V', 'wide', 'ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഇത് അത്യാവശ്യമാണ്.')],
 'ഒപ്പിട്ട കരാർ\nമാത്രം വിശ്വസിക്കുക', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='വാട്ട്സാപ്പ് സന്ദേശങ്ങൾ മാത്രം ബിസിനസ് കരാറായി കണക്കാക്കാനാവില്ല. ഡീൽ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='WhatsApp messages alone are not business contracts. Comment DEAL.',
 cap_mg='WhatsApp sandeshangal mathram business contract aayi kanakkanavilla. Comment DEAL.')

duo('bzd072', 'distributor_deal', 'B', 'metro', 'റദ്ദാക്കിയ ഓർഡറിലെ തുണി ആര്\nഎടുക്കും?', [('A', 'wide', 'കിരണേ, പെട്ടെന്ന് ഓർഡർ കാൻസൽ ചെയ്താൽ നഷ്ടം വരും.'), ('V', 'V', 'അഞ്ജലീ, മുന്നേ കരാറിൽ ഇത് എഴുതി വെച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'റദ്ദാക്കൽ വ്യവസ്ഥകൾ വ്യക്തമായിരിക്കണം.'), ('V', 'wide', 'നഷ്ടപരിഹാരം സംബന്ധിച്ച് മുൻകൂട്ടി സംസാരിക്കുക.')],
 'റദ്ദാക്കൽ വ്യവസ്ഥ\nകരാറിൽ ചേർക്കുക', topics.CTAS['b2b'][1], theme='crm',
 cap_ml='ഓർഡർ റദ്ദാക്കുമ്പോൾ ഉണ്ടാകുന്ന നഷ്ടത്തെക്കുറിച്ച് കരാറിൽ വ്യക്തമാക്കണം. MOU എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Specify cancellation terms and loss coverage in contracts. Comment MOU.',
 cap_mg='Order raddakkumbol undakunna nashtathekkurichu contractil vyakthamakkanam. Comment MOU.')
