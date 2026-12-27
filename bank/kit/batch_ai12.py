# kit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd053', 'online_seller', 'A', 'home', 'ഓൺലൈൻ വിൽപനയ്ക്ക് GST നിർബന്ധമാണോ?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വിൽപനയ്ക്ക് GST ആദ്യമേ വേണമെന്നത് ശരിയാണോ?'), ('V', 'V', 'സ്നേഹേ, സാധാരണ വിറ്റുവരവ് പരിധി ഇതിന് ബാധകമല്ലേ?'), ('A', 'A', 'മാർക്കറ്റ് പ്ലേസ് വഴി വിൽക്കുമ്പോൾ GST മുൻകൂട്ടി വേണം.'), ('V', 'wide', 'കൂടെ ബ്രാൻഡ് പേര് സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്കും ചെയ്യാം.')],
 'ഓൺലൈൻ വിൽപനയ്ക്ക്\nനിയമങ്ങൾ മാറും', topics.CTAS['kit'][1], theme='faq',
 cap_ml='വെബ്സൈറ്റ് അല്ലെങ്കിൽ മാർക്കറ്റ് പ്ലേസ് വഴി സാധനങ്ങൾ വിൽക്കാൻ GST വേണം. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ട്രേഡ്മാർക്ക് ഉപയോഗിക്കാം. ഓൺലൈൻ ബിസിനസിൽ മറ്റ് എന്തൊക്കെ സംശയങ്ങളുണ്ട്?',
 cap_en='Selling online through marketplaces usually requires GST registration. You should also consider registering a trademark for your brand. What doubts do you have about starting online?',
 cap_mg='Website allenkil marketplace vazhi saadhanangal vilkkaan GST venam. Ningalude brand surakshithamaakkaan trademark upayogikkaam. Online businessil mattenthokke samshayangalund?')

duo('ktd054', 'tech_startup', 'A', 'rooftop', 'ടെക് സ്റ്റാർട്ടപ്പിന് KSUM യൂണിക്ക്\nഐഡി വേണോ?', [('A', 'wide', 'ശ്യാമേ, ടെക് സ്റ്റാർട്ടപ്പിന്റെ DPIIT അംഗീകാരം എന്തിന് എടുക്കണം?'), ('V', 'V', 'ആര്യേ, കമ്പനി Private Limited ആയി രജിസ്റ്റർ ചെയ്താലോ?'), ('A', 'A', 'DPIIT കൂടെ KSUM യൂണിക്ക് ഐഡിയും വലിയ സഹായമാണ്.'), ('V', 'wide', 'ഫണ്ടിംഗും ബൗദ്ധിക സ്വത്തും കൃത്യമായി സംരക്ഷിക്കണം.')],
 'ടെക് സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ\nഅംഗീകാരങ്ങൾ സഹായിക്കും', topics.CTAS['kit'][1], theme='new',
 cap_ml='ടെക് സ്റ്റാർട്ടപ്പുകൾക്ക് Private Limited ഘടനയാണ് അനുയോജ്യം. DPIIT അംഗീകാരവും KSUM യൂണിക്ക് ഐഡിയും ആനുകൂല്യങ്ങൾ നേടാൻ സഹായിക്കും. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന്റെ ഘടന ഏതാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Private Limited is preferred for tech startups. DPIIT recognition and KSUM unique ID unlock government benefits. Comment your startup doubts below.',
 cap_mg='Tech startuppukalkk Private Limited ghadana aanu anuyojyam. DPIIT anngeekaaravum KSUM unique IDyum aanukoolyangal nedaan sahaayikkum. Ningalude startupinte ghadana ethann? Comment cheyyoo.')

duo('ktd055', 'exporter', 'B', 'beach', 'കയറ്റുമതി ബിസിനസിന് IEC ലൈസൻസ് എവിടെ\nകിട്ടും?', [('A', 'wide', 'നിഖിലേ, കയറ്റുമതി ബിസിനസിന് DGFT നൽകുന്ന IEC ആവശ്യമാണോ?'), ('V', 'V', 'ദിവ്യേ, ബാങ്കിൽ AD കോഡ് മാത്രം രജിസ്റ്റർ ചെയ്താൽ പോരേ?'), ('A', 'A', 'IEC കൂടാതെ GST, RCMC എന്നിവയും ആവശ്യമാണ്.'), ('V', 'wide', 'ഓരോ രാജ്യത്തേക്കും കൃത്യമായ രേഖകൾ വേണം.')],
 'കയറ്റുമതി തുടങ്ങാൻ\nരേഖകൾ നിർബന്ധമാണ്', topics.CTAS['kit'][1], theme='faq',
 cap_ml='ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ DGFT വഴി IEC എടുക്കണം. ബാങ്കിൽ AD കോഡും കൗൺസിലുകളിൽ RCMC യും എടുക്കേണ്ടി വരും. കയറ്റുമതി സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്താണ് അറിയേണ്ടത്?',
 cap_en='To export goods abroad, an IEC from DGFT is required. AD code registration with your bank and RCMC are also needed. Ask your export compliance questions in the comments.',
 cap_mg='Ulppannangal videshathekk ayakkaan DGFT vazhi IEC edukkanam. Bankil AD codum councilsil RCMC yum edukkendathayi varum. Kayattumathi sambandhich ningalkk enthaan ariyendath?')

duo('ktd057', 'manufacturer', 'B', 'classroom', 'നിർമ്മാണ യൂണിറ്റിന് Pollution അനുമതി\nവേണോ?', [('A', 'wide', 'ആദർശേ, നിർമ്മാണ യൂണിറ്റിന്റെ K-SWIFT വഴി അപേക്ഷ അയച്ചോ?'), ('V', 'V', 'നിമ്മീ, തൊഴിൽ മലിനീകരണ ബോർഡ് അനുമതികൾ വേണോ?'), ('A', 'A', 'വ്യവസായത്തിന്റെ വലുപ്പം അനുസരിച്ച് ഫയർ അനുമതി വേണം.'), ('V', 'wide', 'നിശ്ചിത ഉൽപ്പന്നങ്ങൾക്ക് BIS ഗുണനിലവാരവും വേണം.')],
 'നിർമ്മാണ യൂണിറ്റിന്\nഅനുമതികൾ ഉറപ്പാക്കൂ', topics.CTAS['kit'][1], theme='new',
 cap_ml='ഫാക്ടറി അല്ലെങ്കിൽ നിർമ്മാണ യൂണിറ്റ് തുടങ്ങുമ്പോൾ Udyam, Pollution Control Board അനുമതികൾ വേണം. K-SWIFT വഴി അനുമതികൾ എളുപ്പത്തിൽ അപേക്ഷിക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Manufacturing units need Udyam and Pollution Control Board clearances. K-SWIFT single window helps streamline applications. Comment your questions below for our next reels.',
 cap_mg='Factory allenkil nirmaana unit thudangumpol Udyam, Pollution Control Board anumathigal venam. K-SWIFT vazhi anumathigal eluppathil apekshikkaam. Ningalkk ithil enth samshayamaann? Comment cheyyoo, nalla chodhyangalkk njangal reel cheyyum.')

