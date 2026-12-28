# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd134', 'new_company_acc', 'B', 'rooftop', 'ജി.എസ്.ടി GSTR-1\nതെറ്റിയാൽ GSTR-3B\nശരിയാകുമോ?', [('A', 'wide', 'ശ്യാമേ, സെയിൽസ് വിവരങ്ങൾ കൊടുത്തു, പക്ഷേ ഒരു തെറ്റ്.'), ('V', 'V', 'ആര്യേ, ഇനി 3B ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'GSTR-1 ലെ തെറ്റ് ആദ്യം GSTR-1A വഴി മാറ്റണം.'), ('V', 'wide', 'അതിന് ശേഷമേ അടുത്തത് ചെയ്യാവൂ.')],
 'തെറ്റുകൾ തിരുത്താൻ\nGSTR-1A ഉപയോഗിക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി സെയിൽസ് കണക്കുകൾ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to check in GST sales data. Share this with your business friend.',
 cap_mg='GST sales details nalkumbol sradhikkuka. Ethu friendinu send cheyyu.')

duo('acd135', 'nil_filer', 'A', 'hospital', 'കട പൂട്ടിയിട്ടും\nജി.എസ്.ടി നമ്പർ\nബാക്കിയാണോ?', [('A', 'wide', 'ജോസഫേ, കട പൂട്ടി നാട് വിട്ടു, ജി.എസ്.ടി നമ്പർ അവിടെയുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ബിസിനസ് ഇല്ലെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'റിട്ടേൺ നൽകാതിരുന്നാൽ നോട്ടിസ് വരും.'), ('V', 'wide', 'കൃത്യമായി നടപടികൾ ചെയ്യുക.')],
 'ബിസിനസ് പൂട്ടിയാലും\nറിട്ടേൺ നൽകണം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കട പൂട്ടിയാലും ജി.എസ്.ടി നടപടികൾ ബാക്കിയാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Even if the shop is closed, GST compliance matters. Share this video.',
 cap_mg='Kada pootiyalum GST procedures undu. Ethu send cheyyu.')

duo('acd136', 'small_trader_acc', 'B', 'classroom', 'പുതിയ ഇൻകം ടാക്സ്\nആക്ട് വന്നപ്പോൾ\nഎന്ത് മാറി?', [('A', 'wide', 'ആദർശേ, പഴയ നിയമം മാറി പുതിയത് വന്നിട്ടുണ്ട്.'), ('V', 'V', 'നിമ്മീ, ഇനി സെക്ഷൻ നമ്പറുകൾ പഴയതുപോലെ കിട്ടുമോ?'), ('A', 'A', 'പുതിയ നിയമത്തിൽ ടാക്സ് വർഷം എന്ന രീതിയാണ്.'), ('V', 'wide', 'മാറ്റങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.')],
 'നിയമങ്ങൾ മാറുമ്പോൾ\nകണക്കുകളും മാറ്റുക', topics.CTAS['acc'][0], theme='faq',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമത്തെക്കുറിച്ച് അറിയാമോ? ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know about the new income tax act? Send this to your friend.',
 cap_mg='Puthiya income tax niyamam ariyamo? Ethu friendinu send cheyyu.')
