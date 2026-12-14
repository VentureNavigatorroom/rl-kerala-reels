# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd015', 'raising_round', 'B', 'office', 'കമ്പനി വാല്യുവേഷൻ എപ്പോൾ വേണം?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റ്മെന്റ് എടുക്കുമ്പോൾ വാല്യുവേഷൻ വേണം.'), ('V', 'V', 'നേഹ, അത് ഏത് സമയത്താണ് കൃത്യമായി ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഫണ്ടിംഗ് റൗണ്ട് തുടങ്ങുമ്പോൾ തന്നെ ഇത് നോക്കണം.'), ('V', 'wide', 'കൃത്യമായ മൂല്യം നിശ്ചയിക്കാൻ ഇത് സഹായിക്കും.')],
 'വാല്യുവേഷൻ കൃത്യമാക്കുക.\nവളർച്ച വേഗത്തിലാക്കുക.', topics.CTAS['val'][0], theme='crm',
 cap_ml='കമ്പനി വാല്യുവേഷൻ എപ്പോൾ വേണമെന്ന് നോക്കാം. ഇൻവെസ്റ്റ്മെന്റ് എടുക്കുമ്പോൾ ഇത് വളരെ പ്രധാനമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ എഴുതൂ.',
 cap_en='Learn when company valuation is actually needed during fundraising. Drop your questions below.',
 cap_mg='Company valuation eppozhanu vendathu? Investment edukumbol ithu rombha mukhyamanu. Commentsil ezhuthu.')

duo('qvd016', 'esop_plan', 'A', 'library', 'ഇസോപ്പ് നൽകാൻ വാല്യുവേഷൻ വേണോ?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകുമ്പോൾ കണക്കുകൾ വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് നിയമപരമായി പാലിക്കേണ്ട ഒരു കാര്യമാണോ?'), ('A', 'A', 'ഓഹരികൾ നൽകുമ്പോൾ കൃത്യമായ മൂല്യം കണക്കാക്കണം.'), ('V', 'wide', 'ഓഹരി ഉടമകൾ എല്ലാവരും ഇത് ശ്രദ്ധിക്കണം.')],
 'ഇസോപ്പ് നൽകും മുൻപ്\nമൂല്യം കൃത്യമായി അറിയുക.', topics.CTAS['val'][1], theme='faq',
 cap_ml='ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകുമ്പോൾ വാല്യുവേഷൻ ആവശ്യമുണ്ടോ? ഈ നിയമം അറിയുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is valuation required for issuing ESOPs? Know the rule. Send this to someone who needs it.',
 cap_mg='ESOP kodukumbol valuation thevayondu? Indhi rules ariyan idthu send cheyyu.')

duo('qvd019', 'share_transfer', 'A', 'classroom', 'ഷെയർ മാറ്റുമ്പോൾ വാല്യുവേഷൻ വേണോ?', [('A', 'wide', 'ആദർശേ, കമ്പനിയുടെ ഷെയറുകൾ മറ്റൊരാൾക്ക് കൈമാറണം.'), ('V', 'V', 'നിമ്മീ, അതിന് വാല്യുവേഷൻ റിപ്പോർട്ട് ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ആധികാരികമായ കണക്കുകൾ ഇതിന് നിർബന്ധമാണ്.'), ('V', 'wide', 'ചാർട്ടേർഡ് അക്കൗണ്ടന്റിന്റെ സഹായം തേടാം.')],
 'ഷെയർ കൈമാറ്റം\nനിയമപ്രകാരം ചെയ്യുക.', topics.CTAS['val'][0], theme='faq',
 cap_ml='കമ്പനി ഷെയറുകൾ കൈമാറ്റം ചെയ്യുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് എന്തിനാണ് എന്ന് അറിയുക. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Know why a valuation report is needed during share transfers. Drop your thoughts in comments.',
 cap_mg='Share transfer pannumbol valuation report ethukku thevai? Commentil sollungal.')
