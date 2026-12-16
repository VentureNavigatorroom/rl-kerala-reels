# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd126', 'nri_investing', 'A', 'home', 'വിദേശത്തുനിന്ന് നാട്ടിലെ കമ്പനിയിൽ പണം', [('A', 'wide', 'അരുണേ, വിദേശത്തുനിന്ന് നാട്ടിലെ കമ്പനിയിൽ പണം നിക്ഷേപിച്ചാൽ ഫയലിംഗ് വേണം.'), ('V', 'V', 'സ്നേഹേ, ഷെയർ നൽകി മുപ്പത് ദിവസത്തിനകം എഫ് സി ജി പി ആർ നൽകണം.'), ('A', 'A', 'ഇത് കൃത്യസമയത്ത് ചെയ്തില്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പാലിക്കുന്നത് കമ്പനിക്ക് നല്ലതാണ്.')],
 'വിദേശ നിക്ഷേപങ്ങളിൽ\nകൃത്യമായ ഫയലിംഗ് വേണം', topics.CTAS['nri'][0], theme='new',
 cap_ml='വിദേശത്തുനിന്ന് കമ്പനിയിലേക്ക് പണം വരുമ്പോൾ ചെയ്യേണ്ട ഫയലിംഗുകളെക്കുറിച്ച് അറിയാമോ? ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് പങ്കുവെക്കൂ.',
 cap_en='Know the essential filings required when receiving investments from non-residents into your company.',
 cap_mg='Videshathuninnu companykku panam varumbol cheyyenda filingukalkkurichu ariyamo?')

duo('pvd127', 'returnee_loan', 'B', 'rooftop', 'ലോൺ തുകയെക്കുറിച്ചുള്ള തെറ്റായ ധാരണ', [('A', 'wide', 'ശ്യാമേ, നാട്ടിൽ ചെറിയൊരു ബിസിനസ് തുടങ്ങാൻ മുപ്പത് ലക്ഷത്തിന്റെ ലോൺ ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, ബാങ്ക് ലോൺ നൽകുന്നത് നിബന്ധനകൾക്കനുസരിച്ചാണ്.'), ('A', 'A', 'പദ്ധതിയുടെ തുകയും മറ്റ് കാര്യങ്ങളും ബാങ്കാണ് തീരുമാനിക്കുന്നത്.'), ('V', 'wide', 'ശരിയായ രീതിയിൽ അപേക്ഷിച്ചാൽ മാത്രമേ നടപടികൾ നടക്കൂ.')],
 'ബാങ്ക് മാനദണ്ഡങ്ങൾ അറിഞ്ഞ്\nമാത്രം ലോണിന് ശ്രമിക്കുക', topics.CTAS['nri'][1], theme='crm',
 cap_ml='ബിസിനസ് ലോണിന് അപേക്ഷിക്കുമ്പോൾ ബാങ്ക് മാനദണ്ഡങ്ങൾ എന്തൊക്കെയാണെന്ന് കൃത്യമായി മനസ്സിലാക്കുക.',
 cap_en='Understand bank norms clearly before applying for business loans to avoid rejections.',
 cap_mg='Business loaninu abeshikkumbol bank manadandangal enthennanu krithyamayi manassilakkuka.')

duo('pvt128', 'mudra_repeat', 'A', 'library', '3 കാര്യം: മുദ്ര ലോൺ എടുക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, ചെറിയ മുദ്ര ലോൺ അടച്ചുതീർത്താൽ ഉടൻ വലിയ തുക കിട്ടുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, തരുൺ പ്ലസ് ലോൺ ലഭിക്കാൻ പഴയ ലോൺ പൂർണ്ണമായും അടച്ചുതീർക്കണം.'), ('A', 'A', 'ബാങ്കിന്റെ പരിശോധനയ്ക്ക് ശേഷമേ അടുത്ത ഘട്ടം നടക്കൂ.'), ('V', 'wide', 'കടങ്ങൾ കൃത്യമായി തീർക്കുന്നത് അടുത്ത ലോണിന് സഹായിക്കും.')],
 'മുദ്ര ലോൺ വിവരങ്ങൾ\nശ്രദ്ധയോടെ മനസിലാക്കുക', topics.CTAS['nri'][1], theme='tip',
 cap_ml='മുദ്ര ലോൺ തുക വർദ്ധിപ്പിക്കുന്നതിനുള്ള മാനദണ്ഡങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='Check out the criteria for stepping up your Mudra loan amount through proper repayment.',
 cap_mg='Mudra loan thuka vardhippikkunnu manadandangal enthennanu nokkam.')

duo('pvd129', 'gulf_returnee', 'A', 'rooftop', 'സബ്സിഡി തുക ഉടൻ കിട്ടും എന്ന് കരുതി', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് തുടങ്ങി ഉടൻ തന്നെ സബ്സിഡി തുക അക്കൗണ്ടിൽ വരുമെന്ന് കരുതി.'), ('V', 'V', 'ആര്യേ, സബ്സിഡി ലഭിക്കുന്നതുമായി ബന്ധപ്പെട്ട് കൃത്യമായ സമയപരിധി പറയാനാകില്ല.'), ('A', 'A', 'ബാങ്കുകളും ബന്ധപ്പെട്ട വകുപ്പുകളുമാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('V', 'wide', 'ധൃതിപിടിച്ച് കണക്കുകൂട്ടലുകൾ നടത്താതിരിക്കുക.')],
 'സബ്സിഡി തുകയെക്കുറിച്ചുള്ള\nതെറ്റായ ധാരണകൾ ഒഴിവാക്കുക', topics.CTAS['nri'][0], theme='crm',
 cap_ml='സർക്കാർ സബ്സിഡികൾ ലഭിക്കുന്നതുമായി ബന്ധപ്പെട്ട കാര്യങ്ങൾ കൃത്യമായി അറിഞ്ഞിരിക്കുക.',
 cap_en='Be aware of how government subsidy disbursement processes actually work.',
 cap_mg='Sarkar subsidies labhikkunnu bandhappetta karyangal krithyamayi arinjirikkuka.')

duo('pvd130', 'nri_investing', 'B', 'home', 'ഗൾഫിലുള്ള സുഹൃത്തിന് ബിസിനസ് തുടങ്ങാൻ', [('A', 'wide', 'അരുണേ, ഗൾഫിലുള്ള സുഹൃത്ത് നാട്ടിലെ പുതിയ ബിസിനസിൽ പണം മുടക്കാൻ ആഗ്രഹിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇങ്ങനെ പുറത്തുനിന്നുള്ള നിക്ഷേപങ്ങൾക്ക് കൃത്യമായ രേഖകൾ വേണം.'), ('A', 'A', 'എഫ് സി ജി പി ആർ ഫയലിംഗ് കൃത്യസമയത്ത് തന്നെ ചെയ്യണം.'), ('V', 'wide', 'നിയമപരമായ കാര്യങ്ങളിൽ വിദഗ്ദ്ധരുടെ സഹായം തേടാം.')],
 'ഈ വീഡിയോ കൂട്ടുകാരന്\nഉടൻ അയച്ചു കൊടുക്കൂ', topics.CTAS['nri'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്ന് നാട്ടിലെ ബിസിനസിൽ പണം മുടക്കാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video right away to your friend planning to invest in a business back home.',
 cap_mg='Gulfil ninnu naattile businessil panam mudakkan agrahikkunna ningalude koottukaran ee video ayachu kodukku.')

