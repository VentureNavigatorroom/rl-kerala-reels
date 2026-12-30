# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd073', 'ten_staff', 'A', 'beach', 'ശമ്പളം കുറവാണെങ്കിൽ ESI വിഹിതം വേണോ?', [('A', 'wide', 'നിഖിലേ, ദിവസക്കൂലി 176 വരെയാണെങ്കിൽ ജീവനക്കാരൻ ESI കൊടുക്കണമോ?'), ('V', 'V', 'ദിവ്യേ, ജീവനക്കാരന്റെ വിഹിതം പിടിക്കേണ്ടതില്ലേ?'), ('A', 'A', 'കുറഞ്ഞ കൂലിയുള്ളവരുടെ ജീവനക്കാരന്റെ വിഹിതം ഒഴിവാക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'പക്ഷേ തൊഴിലുടമയുടെ വിഹിതം കൃത്യമായി നൽകണം.')],
 'തൊഴിലുടമ വിഹിതം\nകൃത്യമായി നൽകണം', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ദിവസക്കൂലി 176 രൂപ വരെയുള്ള ജീവനക്കാർ ESI വിഹിതം നൽകേണ്ടതില്ല. എന്നാൽ തൊഴിലുടമയുടെ വിഹിതം അടയ്ക്കണം. കൂടുതൽ അറിയാൻ ESIC എന്ന് കമന്റ് ചെയ്യൂ. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Employees earning up to 176 daily wage are exempt from employee share of ESI. Employer must still contribute. Comment ESIC for details. Share this with a friend starting a business.',
 cap_mg='Divasakkooli 176 vare ulla staff-nu ESI share illaa. Pakshe employer share adakkanam. Details-nu ESIC ennu comment cheyyu. Ithu ningalude friend-nu ayachu kodukkoo.')

duo('pyd074', 'ten_staff', 'A', 'rooftop', 'ESIC വിഹിതം എത്ര ശതമാനമാണ്?', [('A', 'wide', 'ശ്യാമേ, ESIC വിഹിതം ശമ്പളത്തിന്റെ എത്ര ശതമാനമാണ്?'), ('V', 'V', 'ആര്യേ, ജീവനക്കാരനും സ്ഥാപനത്തിനും ഒരേ നിരക്കാണോ?'), ('A', 'A', 'ജീവനക്കാരൻ 0.75 ശതമാനവും സ്ഥാപനം 3.25 ശതമാനവും നൽകണം.'), ('V', 'wide', 'പത്ത് ജീവനക്കാരായാൽ ESIC വിവരങ്ങൾ കൃത്യമായി സൂക്ഷിക്കണം.')],
 'നിങ്ങൾക്ക് ഇതിൽ എന്ത്\nസംശയമാണ്? കമന്റ് ചെയ്യൂ', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ESIC വിഹിതം ജീവനക്കാരൻ 0.75% ഉം സ്ഥാപനം 3.25% ഉം ആണ് നൽകേണ്ടത്. 10 ജീവനക്കാരായാൽ ഇത് ബാധകമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. വിവരങ്ങൾക്ക് ESIC എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='ESI contribution rates are 0.75 percent for employee and 3.25 percent for employer. Comment your questions below for our next reels and comment ESIC for more details.',
 cap_mg='ESIC contribution employee 0.75 percent-um employer 3.25 percent-um aanu. Ningalkku ithil enthaanu samshayam? Comment cheyyu, nalla chodyangalkku reel cheyyam. Details-nu ESIC ennu comment cheyyu.')

