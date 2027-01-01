# val: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd202', 'raising_round', 'B', 'office', 'ഇൻവെസ്റ്ററെ കാണും മുൻപ്\nവാല്യുവേഷൻ ആവശ്യമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്ററെ കാണാൻ വാല്യുവേഷൻ വേണോ?'), ('V', 'V', 'നേഹ, റിപ്പോർട്ട് ഇല്ലാതെ സംസാരിച്ചൂടെ?'), ('A', 'A', 'ഫണ്ടിംഗ് ലഭിക്കാൻ CA വാല്യുവേഷൻ സഹായിക്കും'), ('V', 'wide', 'ശരിയായ റിപ്പോർട്ട് ധൈര്യം തരും')],
 'ഇൻവെസ്റ്റർ മീറ്റിംഗിന് മുൻപ്\nവാല്യുവേഷൻ കരുതൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാരുമായി സംസാരിക്കും മുൻപ് ശരിയായ വാല്യുവേഷൻ റിപ്പോർട്ട് കരുതുന്നത് പിച്ച് ചെയ്യാനുള്ള ധൈര്യം കൂട്ടും. തുടക്കത്തിലെ കമ്പനികൾക്ക് ഭാവിയിലെ വരുമാന സാധ്യത നോക്കി വാല്യുവേഷൻ ചെയ്യാം. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന്റെ മൂല്യം കൃത്യമായി അറിഞ്ഞിട്ടുണ്ടോ?',
 cap_en='Having a proper valuation report before pitching to investors builds confidence. Early stage companies can rely on projections and market potential. Have you calculated your startup value?',
 cap_mg='Investor direct kaanum munpe valuation report karuthunnath nallathanu. Thudakkathil business projections vech valuation cheyyaam. Ningalude startup value ariyo?')

duo('qvd204', 'partner_exit', 'A', 'home', 'പാർട്ണർ പിരിയുമ്പോൾ\nവാല്യുവേഷൻ നിർബന്ധമാണോ?', [('A', 'wide', 'അരുണേ, പാർട്ണർ ഇറങ്ങുമ്പോൾ വാല്യുവേഷൻ നിർബന്ധമാണോ?'), ('V', 'V', 'സ്നേഹേ, പരസ്പരം സംസാരിച്ച് തുക തീരുമാനിച്ചൂടെ?'), ('A', 'A', 'വാല്യുവേഷൻ ചെയ്താൽ ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാം'), ('V', 'wide', 'കൃത്യമായ കണക്ക് സൗഹൃദം നിലനിർത്തും')],
 'പാർട്ണർ പിരിയുമ്പോൾ\nവാല്യുവേഷൻ ചെയ്യൂ', topics.CTAS['val'][0], theme='new',
 cap_ml='ഒരു പാർട്ണർ ബിസിനസിൽ നിന്ന് ഇറങ്ങുമ്പോൾ കമ്പനിയുടെ അന്നത്തെ വാല്യുവേഷൻ നോക്കുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. നെറ്റ് അസ്സെറ്റ് വാല്യൂ അല്ലെങ്കിൽ ക്യാഷ് ഫ്ലോ രീതികൾ ഇതിനായി ഉപയോഗിക്കാം. ഈ വിവരങ്ങൾ കൂടുതൽ അറിയേണ്ടതുണ്ടോ?',
 cap_en='Valuation helps avoid disputes when a partner exits the business. Methods like Net Asset Value or Cash Flow are used based on the situation. Want to know more about this?',
 cap_mg='Partner business-il ninnu irangumbol valuation cheyyunnath tharkangal ozhivakkan sahayikkum. Correct calculation aavashyamaan. Ithy kurich doubt undo?')

duo('qvd206', 'share_transfer', 'B', 'metro', 'ഷെയർ മാറ്റുമ്പോൾ\nവാല്യുവേഷൻ പഴയത് പോരേ?', [('A', 'wide', 'കിരണേ, ഷെയർ ട്രാൻസ്ഫറിന് പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, കഴിഞ്ഞ കൊല്ലത്തെ റിപ്പോർട്ട് കൈയിലുണ്ടല്ലോ?'), ('A', 'A', 'വാല്യുവേഷൻ നിർദ്ദിഷ്ട തീയതിയിലേക്കും ആവശ്യത്തിനുമുള്ളതാണ്'), ('V', 'wide', 'തിയതിയും ആവശ്യവും മാറുമ്പോൾ പുതിയത് വേണം')],
 'ഷെയർ കൈമാറ്റത്തിന്\nപുതിയ വാല്യുവേഷൻ എടുക്കൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ ഒരു പ്രത്യേക തീയതിയിലേക്കും ആവശ്യത്തിലേക്കു മാത്രമുള്ളതാണ്. സമയം കഴിയുമ്പോഴോ പുതിയ ആവശ്യങ്ങൾ വരുമ്പോഴോ അപ്\u200cഡേറ്റ് ചെയ്യണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ, മറുപടി നൽകാം.',
 cap_en='Valuation reports are date and purpose specific. They need to be updated as business progresses or purpose changes. Comment your questions below for a reel response.',
 cap_mg='Valuation report oru specific date and purpose-nu mathramullathaanu. Samayam kazhiyumbol new report edukkanam. Ningalkk ithil enthu samshayamuullath? Comment cheyyoo, nalla chodyangalkk njangal reel cheyyum.')

duo('qvd207', 'share_transfer', 'A', 'library', 'ഷെയർ വാല്യുവേഷന്\nഏതാണ് ശരിയായ രീതി?', [('A', 'wide', 'അനൂപേ, ഷെയർ വാല്യുവേഷന് ഏത് രീതിയാണ് ഉപയോഗിക്കുക?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഒരു കണക്ക് മാത്രം നോക്കിയാൽ പോരേ?'), ('A', 'A', 'DCF, കംപാരബിൾസ് അങ്ങനെ പല രീതികളുണ്ട്'), ('V', 'wide', 'ഉദ്ദേശത്തിനനുസരിച്ച് രീതി മാറും')],
 'നിങ്ങളുടെ ബിസിനസ് മിത്രത്തിന്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['val'][1], theme='new',
 cap_ml='ഡിസ്കൗണ്ടഡ് ക്യാഷ് ഫ്ലോ, നെറ്റ് അസ്സെറ്റ് വാല്യൂ തുടങ്ങി പല രീതിയിലാണ് വാല്യുവേഷൻ നടത്തുന്നത്. സ്റ്റാർട്ടപ്പുകൾക്ക് പ്രൊജക്ഷനുകൾ അടിസ്ഥാനമാക്കിയാണ് ഇത് ചെയ്യുക. നിങ്ങളുടെ കമ്പനി ട്രാൻസ്ഫർ ചെയ്യാൻ പോകുന്ന കൂട്ടുകാരന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Methods like Discounted Cash Flow and Net Asset Value are used for valuation. Early startups rely on market potential and projections. Send this to a friend who needs it.',
 cap_mg='DCF, NAV thudangiya mathodukal vechanu valuation cheyyunnath. Startup business nadathunna ningalude suhruthinithu ayachu kodukkoo.')

duo('qvt208', 'raising_round', 'B', 'beach', '3 കാര്യങ്ങൾ:\nവാല്യുവേഷൻ അറിയാൻ', [('A', 'wide', 'നിഖിലേ, വാല്യുവേഷൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യം എന്താണ്?'), ('V', 'V', 'ദിവ്യേ, വരുമാനം ഇല്ലാത്ത സ്റ്റാർട്ടപ്പിന് എങ്ങനെ ചെയ്യും?'), ('A', 'A', 'പ്രൊജക്ഷൻ, മാർക്കറ്റ് പൊട്ടൻഷ്യൽ, ബിസിനസ് മോഡൽ നോക്കണം'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ വാല്യുവേഷൻ എളുപ്പമാക്കും')],
 'കൃത്യമായ കണക്കുകൾ\nശരിയായ വാല്യുവേഷൻ നൽകും', topics.CTAS['val'][0], theme='tip',
 cap_ml='വരുമാനം തുടങ്ങാത്ത കമ്പനികൾക്കും വാല്യുവേഷൻ ചെയ്യാം. ഭാവിയിലെ വരുമാന സാധ്യതയും വിപണിയും ബിസിനസ് മോഡലും നോക്കിയാണ് റിപ്പോർട്ട് തയ്യാറാക്കുക. നിങ്ങളുടെ ബിസിനസിന്റെ പ്രൊജക്ഷൻ തയ്യാറാണോ?',
 cap_en='Startups without revenue can get valuated using business models, projections, and market potential. Accurate financial details make the valuation process smoother. Are your projections ready?',
 cap_mg='Revenue illatha thudakka business-ukalkkum valuation cheyyaam. Projections, market potential thudangiyava aanu nokkuka. Ningalude business projection ready aano?')

