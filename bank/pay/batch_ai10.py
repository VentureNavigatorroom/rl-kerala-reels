# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd065', 'twenty_staff', 'A', 'office', 'ജീവനക്കാർ ഇരുപതായാൽ EPF എപ്പോൾ വരും?', [('A', 'wide', 'രാഹുലേ, സ്ഥാപനത്തിൽ ഇരുപത് ജീവനക്കാരായി.'), ('V', 'V', 'നേഹ, ഇനി EPF രജിസ്ട്രേഷൻ എടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ഇരുപത് പേരായാൽ EPF വരുതിയിൽ വരും.'), ('V', 'wide', 'വേതന പരിധി ഇരുപത്തഞ്ചായിരം ആയി ഉയർത്തിയിട്ടുണ്ട്.')],
 'ഇരുപത് ജീവനക്കാരായാൽ\nEPF പരിധി പരിശോധിക്കൂ', topics.CTAS['pay'][1], theme='new',
 cap_ml='സ്ഥാപനത്തിൽ ജീവനക്കാരുടെ എണ്ണം ഇരുപതായാൽ EPF നിബന്ധനകൾ ബാധകമാകും. ശമ്പള പരിധിയും നിയമങ്ങളും കൃത്യമായി മനസ്സിലാക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='When employee count reaches 20, EPF rules apply. Understand the updated wage ceilings clearly. What questions do you have? Comment below.',
 cap_mg='Sthapanathil staff 20 aayal EPF rules badhakamakum. Salary ceiling niyamangal vyakthamayi manassilakkoo. Ningalude samshayangal comment cheyyoo.')

duo('pyt066', 'salary_split', 'A', 'library', '3 കാര്യം: ശമ്പളം നിശ്ചയിക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, ശമ്പള സ്ലിപ്പ് ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, നിയമപരമായ നിർബന്ധ കാര്യങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'നിയമന കത്ത് നൽകണം, ബേസിക് തുക ശരിയായിരിക്കണം.'), ('V', 'wide', 'അലവൻസ് അമ്പത് ശതമാനം കവിയരുത്.')],
 'ശമ്പള ഘടനയിൽ\nനിയമങ്ങൾ കൃത്യമായി പാലിക്കൂ', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ജീവനക്കാരുടെ ശമ്പളം ക്രമീകരിക്കുമ്പോൾ പ്രധാനപ്പെട്ട കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നിയമന കത്തും അലവൻസ് പരിധികളും കൃത്യമായി പാലിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Pay attention to key legal compliance steps when structuring employee salaries. Share your doubts in the comments.',
 cap_mg='Staff-inte salary structure tayarakkumbol pradhanappetta karyangal sradhikkuka. Ningalude samshayangal comment cheyyoo.')

duo('pyd067', 'new_hires_incentive', 'A', 'metro', 'പുതിയ ആളുകളെ എടുത്താൽ PM-VBRY\nകിട്ടുമോ?', [('A', 'wide', 'കിരണേ, പുതിയ ആളുകളെ എടുത്താൽ പദ്ധതി കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, എന്താണ് PM-VBRY പദ്ധതിയുടെ വിവരം?'), ('A', 'A', 'EPFO രജിസ്റ്റർ ചെയ്തവർക്ക് കേന്ദ്ര സഹായം ലഭിക്കും.'), ('V', 'wide', 'വ്യവസ്ഥകളും കാലാവധിയും പരിശോധിക്കണം.')],
 'പുതിയ നിയമനങ്ങൾക്ക്\nPM-VBRY സഹായം പരിശോധിക്കൂ', topics.CTAS['pay'][1], theme='new',
 cap_ml='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ ലഭിക്കുന്ന PM-VBRY പദ്ധതിയെക്കുറിച്ച് അറിഞ്ഞിരിക്കുക. അർഹതയും നിബന്ധനകളും കൃത്യമായി പരിശോധിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Learn about PM-VBRY support when hiring new staff. Verify eligibility conditions properly. What questions do you have? Comment below.',
 cap_mg='Puthiya staff-ine edukkumbol PM-VBRY padhathi kurichu arinjirikkuka. Arhatha പരിശോധിക്കുക. Ningalude samshayangal comment cheyyoo.')
