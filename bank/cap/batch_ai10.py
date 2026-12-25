# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd151', 'pre_round', 'B', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു\nഫുള്ളി ഡൈല്യൂട്ടഡ് കണക്ക് എവിടെ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിക്ഷേപം വരും മുൻപ് കയ്യിലെ ഷെയർ കണക്ക് നോക്കണം.'), ('V', 'V', 'നേഹ, ഡൈല്യൂട്ടഡ് എന്നാൽ എന്താണ്?'), ('A', 'A', 'ഇസോപ് പൂളും കൺവെർട്ടിബിൾ നോടും കൂട്ടുമ്പോൾ ഉള്ള ആകെ ഓഹരി.'), ('V', 'wide', 'ഇത് കൃത്യമല്ലെങ്കിൽ ഡ്യൂ ഡിലിജൻസിൽ പണി കിട്ടും.')],
 'നിക്ഷേപത്തിന് മുൻപ്\nകണക്ക് നോക്കൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='കമ്പനിയിൽ നിക്ഷേപം വരുന്നതിന് മുൻപ് ക്യാപ് ടേബിൾ കൃത്യമായിരിക്കണം. ഫുള്ളി ഡൈല്യൂട്ടഡ് കണക്കുകൾ പരിശോധിക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep your cap table updated before investors check it. Make sure fully diluted shares are clear. Comment CAPTABLE for details.',
 cap_mg='Nikkam varum munpu cap table clear aakki vekkuka. Fully diluted shares check cheyyuka. Details ariyan CAPTABLE ennu comment cheyyuka.')

duo('ctd153', 'share_transfer', 'A', 'rooftop', 'ഷെയർ കൈമാറ്റം ചെയ്തു\nപിന്നെ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാമ്പ് പേപ്പറിൽ എഴുതിയാൽ മാത്രം ഷെയർ കൈമാറ്റം പൂർത്തിയാകില്ല.'), ('V', 'V', 'ആര്യേ, പിന്നെ എവിടെയൊക്കെ നൽകണം?'), ('A', 'A', 'കമ്പനിയുടെ രജിസ്റ്ററിലും ROC ഫയലിംഗിലും ഇത് രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'ചട്ടങ്ങൾ പാലിച്ചില്ലെങ്കിൽ ഡ്യൂ ഡിലിജൻസിൽ പിടിക്കപ്പെടും.')],
 'ഓഹരി കൈമാറ്റം\nനിയമപ്രകാരം ചെയ്യൂ', topics.CTAS['cap'][0], theme='new',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ രജിസ്റ്ററിലും ROC രേഖകളിലും അത് കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം. കൂടുതൽ അറിയാൻ ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share transfers must be updated in company registers and ROC filings. Comment CAPTABLE to know more.',
 cap_mg='Share transfer cheyyumbol registerilum ROCyilum update cheyyuka. Details ariyan CAPTABLE ennu comment cheyyuka.')

duo('ctd155', 'founder_split', 'A', 'metro', 'തുടക്കത്തിൽ കൊടുത്ത വാക്ക്\nകണക്കിൽ വരുമോ?', [('A', 'wide', 'കിരണേ, ആദ്യകാല സഹായികൾക്ക് വാക്കാൽ ഷെയർ വാഗ്ദാനം ചെയ്യാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇത് രേഖകളിൽ കാണുമോ?'), ('A', 'A', 'ഇത്തരം വാഗ്ദാനങ്ങൾ എഴുതി തയ്യാറാക്കി കൃത്യമായി അംഗീകരിക്കണം.'), ('V', 'wide', 'അല്ലാത്തപക്ഷം പിന്നീട് വലിയ തർക്കങ്ങൾക്ക് വഴിവെക്കും.')],
 'വാക്കുകൾ അല്ല\nരേഖകളാണ് പ്രധാനം', topics.CTAS['cap'][0], theme='crm',
 cap_ml='ആദ്യകാല വാഗ്ദാനങ്ങളും ഷെയർ ഉറപ്പുകളും കൃത്യമായി എഴുതി തയ്യാറാക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Verbal promises of shares should be written down and approved properly. Comment CAPTABLE for more info.',
 cap_mg='Verbal promises ezhuthi vekkanam. Details ariyan CAPTABLE ennu comment cheyyuka.')

duo('ctd157', 'messy_shares', 'B', 'gym', 'ഷെയർ കൊടുത്തു കഴിഞ്ഞു\nPAS-3 നൽകിയോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പുതിയ ഓഹരികൾ നൽകിയാൽ ROC-യിൽ ഫോം നൽകണം.'), ('V', 'V', 'റിയാ, ഏത് ഫോം ആണ് നൽകേണ്ടത്?'), ('A', 'A', 'ഓഹരി അലോട്ട്മെന്റിന് ശേഷം PAS-3 സമർപ്പിക്കേണ്ടതുണ്ട്.'), ('V', 'wide', 'ഇത് ചെയ്യാതിരുന്നാൽ ഭാവിയിൽ വലിയ നിയമക്കുരുക്കാകും.')],
 'അലോട്ട്മെന്റ് കഴിഞ്ഞാൽ\nഉടൻ ഫയൽ ചെയ്യൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ഷെയർ അലോട്ട്മെന്റിന് ശേഷം PAS-3 ഫോം നൽകാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='File PAS-3 after share allotment without delay. Comment CAPTABLE for more information.',
 cap_mg='Share allotmentinu sesham PAS-3 file cheyyuka. Details ariyan CAPTABLE ennu comment cheyyuka.')

