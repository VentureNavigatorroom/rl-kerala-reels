# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd089', 'partner_exit', 'B', 'rooftop', 'പാർട്ണർ പിരിഞ്ഞുപോകുമ്പോൾ\nഷെയർ മൂല്യം\nഎങ്ങനെ തിട്ടപ്പെടുത്തും?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയിൽ നിന്ന് ഒരു പങ്കാളി പുറത്തുപോകുമ്പോൾ തർക്കങ്ങൾ ഒഴിവാക്കാം.'), ('V', 'V', 'ആര്യേ, ഇതിന് എന്ത് രേഖയാണ് വേണ്ടത്?'), ('A', 'A', 'അന്നത്തെ തീയതിയിലെ കമ്പനി മൂല്യം കൃത്യമായി തിട്ടപ്പെടുത്തണം.'), ('V', 'wide', 'ഇത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.')],
 'പങ്കാളി പിരിയുമ്പോൾ\nമൂല്യം കൃത്യമായി കണക്കാക്കുക', topics.CTAS['val'][0], theme='faq',
 cap_ml='ഒരു പങ്കാളി കമ്പനി വിട്ടുപോകുമ്പോൾ ഷെയറുകളുടെ മൂല്യം എങ്ങനെ നിർണ്ണയിക്കണമെന്ന് അറിയാം.',
 cap_en='Learn how company valuation is done when a partner exits the business.',
 cap_mg='Oru partner company vittu pokumbol sharesinte valuvation engane cheyyanamennu ariyu.')

duo('qvd090', 'nri_share_issue', 'B', 'metro', 'வெளிநாட்டில் നിന്ന് നിക്ഷേപം\nഫെയർ വാല്യു\nആര് കണക്കാക്കണം?', [('A', 'wide', 'കിരണേ, പ്രവാസി സുഹൃത്ത് കമ്പനിയിൽ നിക്ഷേപിക്കാൻ താല്പര്യം പ്രകടിപ്പിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, ഷെയർ നൽകാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഫെയർ വാല്യു താഴെയാകരുത്, വിദഗ്ധരുടെ സർട്ടിഫിക്കറ്റ് വേണം.'), ('V', 'wide', 'ചട്ടങ്ങൾ പാലിച്ച് മാത്രം ഓഹരികൾ നൽകുക.')],
 'NRI നിക്ഷേപങ്ങൾ\nസ്വീകരിക്കുമ്പോൾ നിയമങ്ങൾ\nപാലിക്കുക', topics.CTAS['val'][0], theme='new',
 cap_ml='പ്രവാസികൾ കമ്പനിയിൽ നിക്ഷേപിക്കുമ്പോൾ ഫെയർ വാല്യു എങ്ങനെ കണക്കാക്കണമെന്ന് നോക്കാം.',
 cap_en='Understand fair value requirements when accepting investments from non-resident investors.',
 cap_mg='Pravasikal companyyil nishepikkumbol fair value engane kanakakkanamennu nokkam.')

duo('qvd092', 'raising_round', 'A', 'office', 'പഴയ റിപ്പോർട്ട് വെച്ച്\nപുതിയ നിക്ഷേപം\nസ്വീകരിക്കാമോ?', [('A', 'wide', 'രാഹുലേ, മാസങ്ങൾക്ക് മുൻപ് എടുത്ത വാല്യുവേഷൻ റിപ്പോർട്ട് ഇപ്പോഴും ഉപയോഗിക്കാമോ?'), ('V', 'V', 'നേഹ, ഇത് ബിസിനസിന് ബാധകമാണോ?'), ('A', 'A', 'ഓരോ ആവശ്യത്തിനും തീയതിയും സാഹചര്യവും പ്രധാനമാണ്.'), ('V', 'wide', 'വളർച്ചയ്ക്കനുസരിച്ച് റിപ്പോർട്ട് പുതുക്കുക.')],
 'കാലഹരണപ്പെട്ട റിപ്പോർട്ടുകൾ\nപുതിയ ആവശ്യങ്ങൾക്ക് നൽകരുത്', topics.CTAS['val'][1], theme='crm',
 cap_ml='പഴയ വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ പുതിയ നിക്ഷേപങ്ങൾക്ക് ഉപയോഗിക്കാൻ പറ്റുമോ എന്ന് നോക്കാം.',
 cap_en='Check if old valuation reports can be used for new funding rounds.',
 cap_mg='Pazhaya valuation reports puthiya nishepangalkku upayogikkan pattumo ennu nokkam.')

duo('qvd093', 'esop_plan', 'A', 'classroom', 'വരുമാനമില്ലാത്ത സ്റ്റാർട്ടപ്പ്\nമൂല്യം എങ്ങനെ\nകണ്ടുപിടിക്കും?', [('A', 'wide', 'ആദർശേ, തുടക്കത്തിൽ വരുമാനം ഇല്ലാത്ത കമ്പനിയുടെ മൂല്യം എങ്ങനെ നിശ്ചയിക്കും?'), ('V', 'V', 'നിമ്മീ, ഇതിന് എന്താണ് വഴി?'), ('A', 'A', 'മാർക്കറ്റ് പൊട്ടൻഷ്യലും ബിസിനസ് മോഡലും അടിസ്ഥാനമാക്കാം.'), ('V', 'wide', 'ഭാവിയിലെ വളർച്ച മുൻകൂട്ടി കണ്ട് കണക്കാക്കുക.')],
 'വരുമാനമില്ലാത്ത ഘട്ടത്തിലും\nമൂല്യം കണക്കാക്കാൻ വഴിയുണ്ട്', topics.CTAS['val'][1], theme='new',
 cap_ml='വരുമാനം ഇല്ലാത്ത ആദ്യകാല സ്റ്റാർട്ടപ്പുകളുടെ മൂല്യം എങ്ങനെ കണക്കാക്കണമെന്ന് അറിയാം.',
 cap_en='Learn how early-stage startups with no revenue determine their company value.',
 cap_mg='Varumanam illatha adhyakala start-upukalude value engane kanakakkanamennu ariyu.')
