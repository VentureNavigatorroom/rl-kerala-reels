# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd042', 'lab_hardware', 'A', 'rooftop', 'ബയോടെക് ആശയം. ലാബ് എവിടെ?', [('A', 'wide', 'ശ്യാമേ, സ്വന്തമായി ലാബ് തുടങ്ങാൻ വലിയ ചെലവാണ്.'), ('V', 'V', 'ആര്യേ, പിന്നെ എങ്ങനെ പ്രൊട്ടോടൈപ്പ് ഉണ്ടാക്കും?'), ('A', 'A', 'ഇൻകുബേറ്ററുകളിലെ ഫാബ് ലാബ് ഉപയോഗിക്കാം.'), ('V', 'wide', 'യൂനിറ്റുകളുടെ സഹായത്തോടെ ഗവേഷണം എളുപ്പമാക്കാം.')],
 'ലാബ് ഇല്ലെന്ന് കരുതി,\nആശയം ഉപേക്ഷിക്കരുത്.', topics.CTAS['inc'][0], theme='new',
 cap_ml='ഹാർഡ്\u200cവെയറോ ലാബോ ഇല്ലാത്തതിനാൽ പലരും ആശയങ്ങൾ ഉപേക്ഷിക്കാറുണ്ട്. എന്നാൽ ഇൻകുബേറ്ററുകളിലെ പൊതു സൗകര്യങ്ങൾ ഇതിനായി ഉപയോഗപ്പെടുത്താം.',
 cap_en='No lab for your biotech idea? Incubators and Fab Labs provide the hardware access you need.',
 cap_mg='Lab illennu karuthi aashayam upeshikkanda. Incubator lab use cheyyu.')

duo('ibt044', 'grant_received', 'A', 'home', 'ഗ്രാന്റ് അപേക്ഷ നൽകും മുൻപ് 3 കാര്യം.', [('A', 'wide', 'അരുണേ, അപേക്ഷ അയക്കും മുൻപ് എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, കമ്പനി രജിസ്ട്രേഷനും ഡി.പി.ഐ.ഐ.ടി സർട്ടിഫിക്കറ്റും വേണം.'), ('A', 'A', 'കൂടെ വ്യക്തമായ പ്രൊജക്ട് റിപ്പോർട്ടും തയ്യാറാക്കണം.'), ('V', 'wide', 'ഈ തയ്യാറെടുപ്പുകൾ ഇല്ലെങ്കിൽ അപേക്ഷ തള്ളാം.')],
 'കൃത്യമായ രേഖകൾ ഉണ്ടെങ്കിൽ,\nനടപടികൾ എളുപ്പമാകും.', topics.CTAS['inc'][0], theme='tip',
 cap_ml='ഗ്രാന്റിനായി അപേക്ഷിക്കുന്നതിന് മുൻപ് ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് മുൻകൂട്ടി മനസ്സിലാക്കുക. രജിസ്ട്രേഷനും പ്രൊജക്ട് റിപ്പോർട്ടും നിർബന്ധമാണ്.',
 cap_en='Before applying for a grant, make sure your company registration, DPIIT recognition, and project report are ready.',
 cap_mg='Grant application kodukkum munpu registration um reports um ready aakki vekkanam.')

duo('ibd045', 'incubator_offer', 'A', 'metro', 'ഇക്വിറ്റി ചോദിച്ചാൽ ഉടൻ ഒപ്പിടണോ?', [('A', 'wide', 'കിരണേ, സേവനങ്ങൾക്ക് പകരമായി ഓഹരി ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇത് നൽകുന്നത് ഭാവിയിൽ ബാധിക്കുമോ?'), ('A', 'A', 'കരാറിലെ വ്യവസ്ഥകൾ പൂർണ്ണമായി വായിക്കണം.'), ('V', 'wide', 'ഐ.പി ഉടമസ്ഥത നമ്മുടേത് തന്നെയാണെന്ന് ഉറപ്പാക്കണം.')],
 'കരാർ ഒപ്പിടും മുൻപ്,\nഓഹരി വ്യവസ്ഥകൾ പരിശോധിക്കുക.', topics.CTAS['inc'][1], theme='crm',
 cap_ml='ഇൻകുബേറ്റർ കരാറുകളിൽ ഒപ്പിടുമ്പോൾ ഇക്വിറ്റിയും ഐ.പി ഉടമസ്ഥതയും സംബന്ധിച്ച വ്യവസ്ഥകൾ ശ്രദ്ധാപൂർവ്വം വായിക്കണം. നിയമപരമായ സഹായം തേടുന്നത് നന്ന്.',
 cap_en='Read the incubation agreement carefully regarding equity stake and IP ownership before signing.',
 cap_mg='Agreement oppedum munpu equity um IP um eppozhum startupnte koode aayirikkണം ennu urappu varuthuka.')
