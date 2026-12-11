# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd032', 'collab_deal', 'B', 'library', 'എംഒയു മാത്രം പോരാ ഡീൽ ഉറപ്പിക്കാൻ', [('A', 'wide', 'അനൂപേ, കമ്പനിയുമായി ഒരു എംഒയു ഒപ്പിട്ടെന്ന് കൂട്ടുകാരൻ പറഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി മുഴുവൻ ജോലിയും എടുത്തു തുടങ്ങിയാലോ?'), ('A', 'A', 'എംഒയു പലപ്പോഴും നിയമപരമായി ഉറപ്പുള്ള കരാറല്ല.'), ('V', 'wide', 'പൂർണ്ണമായ കരാർ ഒപ്പിട്ട ശേഷം മാത്രം ജോലി തുടങ്ങുക.')],
 'എംഒയു മാത്രം കയ്യിലുണ്ടോ\nജോലി ഉടൻ തുടങ്ങരുത്', topics.CTAS['b2b'][1], theme='faq',
 cap_ml='എംഒയു അല്ലെങ്കിൽ ലെറ്റർ ഓഫ് ഇൻഡന്റ് മാത്രം വെച്ച് മുഴുവൻ ജോലിയും തുടങ്ങരുത്. നിയമപരമായ കരാർ നിർബന്ധമാണ്.',
 cap_en='Do not start full work based on an MoU alone. Make sure a proper legal agreement is signed first.',
 cap_mg='MoU mathram vech full work thudangaruth. Legal agreement venam.')

toon('bzx11', 'corporate_vendor', 'B', {'A': 'ഹരി', 'B': 'അപ്പൂപ്പൻ'}, '45 ദിവസം കഴിഞ്ഞു.\nപണം വന്നില്ല.\nഇനി എന്ത് വഴി?', [('A', 'അപ്പൂപ്പേ, നാല്പത്തിയഞ്ച് ദിവസം കഴിഞ്ഞിട്ടും പണം തന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('B', 'ഹരിേ, ഉദ്യം സപ്ലയർക്ക് പറഞ്ഞ സമയത്ത്, പരമാവധി നാൽപ്പത്തിയഞ്ച് ദിവസത്തിനുള്ളിൽ പണം നൽകണം.'), ('A', 'തന്നില്ലെങ്കിലോ? എന്തെങ്കിലും പരിഹാരം ഉണ്ടോ?'), ('B', 'ഉണ്ട്, പണം വൈകിയാൽ വാങ്ങുന്നയാൾ പലിശ നൽകണം, അതിനായി MSME സമാധാൻ പോർട്ടൽ ഉപയോഗിക്കാം.')],
 {'title': 'പണവും സമയവും', 'rows': [('പരമാവധി സമയം', 'നാല്പത്തിയഞ്ച് ദിവസം'), ('വൈകിയാൽ', 'പലിശ നൽകണം'), ('പോർട്ടൽ', 'MSME സമാധാൻ')], 'total': ('ഉറപ്പ്', 'നിയമപരമായ പരിഹാരം')},
 ['പരമാവധി 45 ദിവസത്തിനുള്ളിൽ പണം നൽകുക.', 'വൈകിയാൽ MSME സമാധാൻ പോർട്ടൽ ഉപയോഗിക്കുക.'],
 'പണം വൈകിയാൽ വിഷമിക്കേണ്ട,\nനിയമം കൂടെയുണ്ട്.', topics.CTAS['b2b'][1], mentor='B', series='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ', ep=11, next='നീണ്ട കരാറിലെ നിരക്ക് മാറ്റങ്ങൾ', scene='office', theme='faq',
 cap_ml='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ, എപ്പിസോഡ് 11: പണം വൈകി ലഭിക്കുമ്പോൾ മൈക്രോ, സ്മോൾ സപ്ലയർമാർക്ക് ലഭിക്കേണ്ട ആനുകൂല്യങ്ങളെക്കുറിച്ച് ഹരി അറിയുന്നു. നാൽപ്പത്തിയഞ്ച് ദിവസത്തിനുള്ളിൽ പണം നൽകേണ്ടതിന്റെയും MSME സമാധാൻ പോർട്ടലിന്റെയും പ്രാധാന്യം അപ്പൂപ്പൻ വിശദീകരിക്കുന്നു. ഇത് പോലുള്ള ബിസിനസ് അറിവുകൾക്കായി ഫോളോ ചെയ്യൂ!\n\nMOU എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en="Hari's First Company Deal, episode 11: Hari learns about payment timelines and MSME Samadhaan for delayed payments. Grandfather explains the 45-day rule for Udyam registered suppliers. Follow for more business tips!\n\nComment MOU!",
 cap_mg="Hari's First Company Deal, episode 11: Panam vaiki kittumbol udyam suppliers nu kittunna anugoolyangal appooppan paranju tharunnu. 45 divasathinullil panam nalkendathum MSME Samadhaan portalum parri ariyan follow cheyyoo!\n\nComment MOU!")

