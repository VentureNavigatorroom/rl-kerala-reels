# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kct184', 'staff_contract', 'B', 'office', '3 കാര്യം:\nസ്റ്റാഫ് നിയമന കരാറിൽ\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിന് നിയമന ഉത്തരവ് നൽകാറുണ്ടോ?'), ('V', 'V', 'നേഹ, ഇല്ല, സാധാരണ വാക്കായാണ് പറയാറ്.'), ('A', 'A', 'ശമ്പളവും ജോലിയുടെ സ്വഭാവവും കരാറിൽ വേണം.'), ('V', 'wide', 'വ്യക്തതയുള്ള കരാർ ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കും.')],
 'കരാർ എഴുതുക\nസുരക്ഷിതരാവുക', topics.CTAS['contract'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് നിയമനത്തിൽ കരാർ എത്രത്തോളം പ്രധാനമാണെന്ന് നോക്കാം. ശമ്പളവും ജോലിയുടെ വിശദാംശങ്ങളും കൃത്യമായി എഴുതി വെക്കണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് പങ്കുവെക്കൂ.',
 cap_en='Learn why proper staff appointment contracts matter for every business. Clear terms prevent future disputes. Send this to a friend starting a business.',
 cap_mg='സ്റ്റാഫ് നിയമനത്തിൽ കരാർ എത്ര പ്രധാനമാണെന്ന് നോക്കാം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.')

duo('kcd185', 'client_deal', 'B', 'library', 'ഫോൺ കോൾ മാത്രം പോരാ\nകരാർ ഉറപ്പാക്കണം', [('A', 'wide', 'അനൂപേ, ഫോണിൽ സംസാരിച്ച് വർക്ക് തുടങ്ങി.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നിട്ട് എന്തെങ്കിലും പ്രശ്നം വന്നോ?'), ('A', 'A', 'ഡെലിവറി തീയതിയും തുകയും കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ കരാറാണ് ഏറ്റവും സുരക്ഷിതം.')],
 'വാക്കുകൾ മാറും\nകരാർ നിലനിൽക്കും', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ഫോണിലെ സംസാരം മാത്രം പോരാ, ക്ലയന്റ് ഡീലുകൾ എഴുതി തയ്യാറാക്കാൻ ശ്രദ്ധിക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Phone conversations are not enough for business deals. Always have a written contract. Send this to someone starting out.',
 cap_mg='ഫോൺ സംസാരം പോരാ, ഡീലുകൾ എഴുതി തയ്യാറാക്കണം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.')

duo('kcd187', 'staff_contract', 'B', 'office', 'ജീവനക്കാരുടെ കരാറിൽ\nരഹസ്യസ്വഭാവം വേണോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ടുപോയാലോ?'), ('V', 'V', 'നേഹ, ബിസിനസ് രഹസ്യങ്ങൾ പുറത്താകുമോ?'), ('A', 'A', 'കോൺഫിഡൻഷ്യാലിറ്റി ക്ലോസ് കരാറിൽ ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'ബിസിനസിന്റെ സുരക്ഷിതത്വത്തിന് ഇത് ആവശ്യമാണ്.')],
 'രഹസ്യങ്ങൾ കാക്കുക\nബിസിനസ് വളർത്തുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ജീവനക്കാരുടെ കരാറുകളിൽ കോൺഫിഡൻഷ്യാലിറ്റി ക്ലോസ് എത്രത്തോളം പ്രധാനമാണെന്ന് നോക്കൂ. ഈ വിവരം സംരംഭകർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Learn why confidentiality clauses are crucial in employment contracts. Send this to a startup founder.',
 cap_mg='ജീവനക്കാരുടെ കരാറിലെ രഹസ്യസ്വഭാവം എത്ര പ്രധാനമാണെന്ന് നോക്കൂ. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.')
