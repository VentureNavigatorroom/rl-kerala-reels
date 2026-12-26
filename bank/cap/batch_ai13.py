# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd172', 'share_transfer', 'B', 'metro', 'ഷെയർ കൈമാറ്റം\nചെയ്തത് രേഖയിൽ\nവന്നില്ലേ?', [('A', 'wide', 'കിരണേ, ഷെയർ ട്രാൻസ്ഫർ കഴിഞ്ഞിട്ടും ROC റെക്കോർഡിൽ പഴയ ആളുടെ പേരാണല്ലോ.'), ('V', 'V', 'അഞ്ജലീ, നമ്മൾ പൈസ വാങ്ങി പേപ്പറിൽ ഒപ്പിട്ടു കൊടുത്തതല്ലേ?'), ('A', 'A', 'അത് പോരാ, കമ്പനി രജിസ്റ്ററിൽ മാറ്റം വരുത്തി ഫോം ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ആ ഷെയർ ഇപ്പോഴും പഴയ ആളുടെ പേരിൽ തന്നെ നിൽക്കും.')],
 'ഫയലിംഗ് കഴിഞ്ഞാലേ\nമാറ്റം പൂർണ്ണമാകൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ പേപ്പറിൽ ഒപ്പിട്ടാൽ മാത്രം പോരാ. കമ്പനി റെക്കോർഡുകളിലും ROC പോർട്ടലിലും ഇത് കൃത്യമായി വരണം. അല്ലെങ്കിൽ നിയമപരമായി അത് പൂർണ്ണമാകില്ല. കൂടുതൽ അറിയാൻ SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Signing a paper is not enough for share transfers. It must be updated in company records and ROC filings to be legally complete. Comment SHARES to learn more.',
 cap_mg='Share transfer cheyyumbol paperil oppittal mathram pora. Company recordsilum ROC portalilum ithu krithyamayi varanam. Allethil niyamaparamayi athu poornamaakilla. Kooduthal ariyan SHARES ennu comment cheyyu.')

duo('ctd173', 'messy_shares', 'B', 'library', 'വാക്കുകൊണ്ട് കൊടുത്ത\nഷെയർ പാരയാകുമോ?', [('A', 'wide', 'അനൂപേ, ആദ്യകാലത്ത് സഹായിച്ചവർക്ക് വാക്കുകൊണ്ട് കുറച്ച് ഷെയർ കൊടുക്കാമെന്ന് പറഞ്ഞിരുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് ഇപ്പോൾ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('A', 'A', 'കൃത്യമായി എഴുതി ഒപ്പിട്ട് ബോർഡ് അംഗീകാരം വാങ്ങിയില്ലെങ്കിൽ പണി കിട്ടും.'), ('V', 'wide', 'പിന്നീട് ഇൻവെസ്റ്റർ വരുമ്പോൾ ഇത് വലിയ തർക്കങ്ങൾക്ക് കാരണമാകും.')],
 'വാഗ്ദാനങ്ങൾ\nരേഖകളിൽ വേണം', topics.CTAS['cap'][0], theme='new',
 cap_ml='തുടക്കത്തിൽ സഹായിച്ചവർക്ക് ഷെയർ വാഗ്ദാനം ചെയ്തിട്ടുണ്ടോ? അത് കൃത്യമായി ഡോക്യുമെന്റ് ചെയ്തില്ലെങ്കിൽ പിന്നീട് വലിയ തലവേദനയാകും. ഇൻവെസ്റ്റർമാർ ഇത്തരം കാര്യങ്ങൾ ഗൗരവമായി കാണും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ? CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Have you promised shares to early helpers? If not documented properly, it can lead to major issues during investor due diligence. Comment CAPTABLE to know more.',
 cap_mg='Thudakkathil sahayichavarkku share vagdhanam cheythittundo? Athu krithyamayi document cheythillengil pinnidu valiya thalavedanayakum. Investors ithu serious ayi kaanum. Ithinekurichu kooduthal ariyano? CAPTABLE ennu comment cheyyu.')

duo('ctd175', 'founder_split', 'B', 'beach', 'പുതിയ റൗണ്ട്\nവരുമ്പോൾ ഓഹരി\nകുറയുമോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ എന്റെ 40 ശതമാനം ഷെയർ കുറയുമോ?'), ('V', 'V', 'ദിവ്യേ, അതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്.'), ('A', 'A', 'പുതിയ ഷെയറുകൾ ഇറക്കുമ്പോൾ പഴയ എല്ലാവരുടെയും ശതമാനം കുറയും.'), ('V', 'wide', 'പക്ഷേ കമ്പനിയുടെ വളർച്ചയിൽ നിങ്ങളുടെ ഓഹരിയുടെ മൂല്യം കൂടും.')],
 'ഡൈല്യൂഷൻ\nസ്വാഭാവികമാണ്', topics.CTAS['cap'][0], theme='crm',
 cap_ml='പുതിയ നിക്ഷേപം വരുമ്പോൾ നിലവിലെ ഓഹരി ഉടമകളുടെ ശതമാനം കുറയുന്നത് എങ്ങനെയാണെന്ന് അറിയാമോ? ഇതിനെ ഡൈല്യൂഷൻ എന്ന് വിളിക്കുന്നു. കൂടുതൽ ബിസിനസ് അറിവുകൾക്കായി CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know how the share percentage of existing owners decreases when new investment comes? This is called dilution. Comment CAPTABLE for more business insights.',
 cap_mg='Puthiya nikshepam varumbol nilavile share udamakalude shathamanam kurayunnath enganeyannu ariyamo? Ithine dilution ennu vilikkunnu. Kooduthal business arivukalkkayi CAPTABLE ennu comment cheyyu.')

duo('ctd176', 'pre_round', 'A', 'classroom', 'ഷെയർ അലോട്ട്മെന്റ്\nകഴിഞ്ഞാൽ PAS-3\nനൽകിയോ?', [('A', 'wide', 'ആദർശേ, കമ്പനിയിൽ പുതിയ ഷെയറുകൾ കൊടുത്തു, ഇനി എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, അലോട്ട്മെന്റ് കഴിഞ്ഞ് ഉടനെ ROC പോർട്ടലിൽ PAS-3 ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ഇത് നൽകാതിരുന്നാൽ ആ ഷെയർ ഇഷ്യൂ നിയമപരമാകില്ല.'), ('V', 'wide', 'ക്യാപ് ടേബിളും സർക്കാർ രേഖകളും തമ്മിൽ എപ്പോഴും ഒത്തുപോകണം.')],
 'PAS-3 ഫയലിംഗ്\nമറക്കരുത്', topics.CTAS['cap'][1], theme='faq',
 cap_ml='പുതിയ ഷെയറുകൾ നൽകുമ്പോൾ PAS-3 എന്ന ഫോം ROC-യിൽ ഫയൽ ചെയ്യാൻ മറക്കരുത്. നിയമപരമായ കൃത്യതയ്ക്ക് ഇത് നിർബന്ധമാണ്. കൂടുതൽ അറിയാൻ SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't forget to file form PAS-3 with ROC when issuing new shares. This is mandatory for legal compliance. Comment SHARES to learn more.",
 cap_mg='Puthiya shares nalkumbol PAS-3 enna form ROC-yil file cheyyan marakkuruthu. Niyamaparaya krithyathaykku ithu nirbandhamanu. Kooduthal ariyan SHARES ennu comment cheyyu.')

toon('ctx13', 'pre_round', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'ഡീറ്റെയിൽഡ് പ്രൊജക്റ്റ് റിപ്പോർട്ട്\nതയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കുക.', [('A', 'അമ്മാവേ, പുതിയ റൗണ്ടിന് മുമ്പ് ഡീറ്റെയിൽഡ് പ്രൊജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ കണക്കുകൾ എങ്ങനെ നോക്കണം?'), ('B', 'ഫാത്തിമയേ, ക്യാപ് ടേബിൾ കൃത്യമാണെന്ന് ഉറപ്പാക്കണം. ഇൻവെസ്റ്റർ വരുമ്പോൾ ഡ്യൂ ഡിലിജൻസിൽ രേഖകൾ പരിശോധിക്കും.'), ('A', 'രേഖകളിൽ വ്യത്യാസം വന്നാൽ എന്താണ് പ്രശ്നം?'), ('B', 'മൊരുക്കങ്ങളും തെറ്റുകളും നിക്ഷേപകരുടെ മുന്നിൽ വലിയ റെഡ് ഫ്ലാഗ് ആയി മാറും.')],
 {'title': 'ഡ്യൂ ഡിലിജൻസ് പരിശോധന', 'rows': [('ക്യാപ് ടേബിൾ', 'കൃത്യമായി സൂക്ഷിക്കുക'), ('രേഖകൾ', 'ഒത്തുനോക്കുക'), ('റെഡ് ഫ്ലാഗ്', 'ഒഴിവാക്കുക')], 'total': ('ശ്രദ്ധിക്കുക', 'കൃത്യത പാലിക്കുക')},
 ['ഡ്യൂ ഡിലിജൻസിൽ രേഖകൾ ഒത്തുനോക്കും.', 'തെറ്റുകൾ വലിയ റെഡ് ഫ്ലാഗ് ആകും.'],
 'കണക്കുകൾ കൃത്യമായി\nസൂക്ഷിക്കുക, നിക്ഷേപകരെ\nധൈര്യമായി സ്വീകരിക്കാം.', topics.CTAS['cap'][1], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=13, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 13: ഡ്യൂ ഡിലിജൻസ് പരിശോധനയെക്കുറിച്ചറിയാം. ഇൻവെസ്റ്റർ വരുമ്പോൾ രേഖകൾ പരിശോധിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Fathimayude Share Kanakku, episode 13: Checking due diligence records. Learn how investors review company documents. Comment SHARES.',
 cap_mg='Fathimayude Share Kanakku episode 13: Due diligence check nookuka. SHARES enn comment cheyyu.')

