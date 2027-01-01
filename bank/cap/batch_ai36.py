# cap: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd280', 'pre_round', 'A', 'office', 'കമ്പനിയുടെ ROC ഫയലിംഗ്\nകൃത്യമാണോ എന്ന് എങ്ങനെയറിയും?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ROC ഫയലിംഗ് സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ കാര്യങ്ങൾ കഴിയുമോ?'), ('V', 'V', 'നേഹ, അല്ല, ബോർഡ് പാസാക്കി കൃത്യമായ ഫോം നൽകണം.'), ('A', 'A', 'അതെ, ഓഹരി നൽകിയാൽ PAS-3 ഫോം ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'രേഖകളും ക്യാപ് ടേബിളും കൃത്യമായി ഒത്തുപോകണം.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയിൽ പുതിയ ഓഹരികൾ നൽകിയാൽ അത് ROCൽ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. അലോട്ട്മെന്റിന് ശേഷം PAS-3 സമർപ്പിക്കണം. നിങ്ങളുടെ കമ്പനി രേഖകൾ കൃത്യമാണോ?',
 cap_en='When new shares are allotted, PAS-3 must be filed with the ROC. Does your cap table match official company records?',
 cap_mg='Company-il puthiya shares nalkiyaal ath ROC-il file cheyyanam. Allotment sesham PAS-3 nalkanam. Ningalude records clear aano?')

duo('ctd281', 'messy_shares', 'A', 'library', 'സഹായം ചെയ്ത ആൾക്ക്\nഓഹരി വാക്കാൽ വാഗ്ദാനം ചെയ്തോ?', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ ആദ്യകാല സഹായിക്ക് ഓഹരി വാക്കാൽ വാഗ്ദാനം ചെയ്തിട്ടുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ക്യാപ് ടേബിളിൽ എങ്ങനെ കാണിക്കും?'), ('A', 'A', 'വാക്കാൽ പറഞ്ഞത് പോരാ, എഴുതി തയ്യാറാക്കി അംഗീകരിക്കണം.'), ('V', 'wide', 'രേഖകളില്ലാത്ത വാഗ്ദാനം പിന്നീട് വലിയ പ്രശ്നമാകും.')],
 'ഓഹരി വാഗ്ദാനങ്ങൾ\nരേഖകളിൽ വ്യക്തമാക്കൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='തുടക്കത്തിൽ സഹായിച്ചവർക്ക് നൽകുന്ന ഓഹരി വാഗ്ദാനങ്ങൾ കൃത്യമായി ബോർഡ് അംഗീകരിച്ച് രേഖപ്പെടുത്തണം. വെറും വാക്കാൽ പറഞ്ഞാൽ നിയമസാധുത ഉണ്ടാകില്ല. നിങ്ങളുടെ കമ്പനിയിൽ ഇത്തരം വാഗ്ദാനങ്ങൾ ഉണ്ടോ?',
 cap_en='Promises of shares to early helpers must be properly written down and approved. Verbal promises can create huge issues later. Have you documented all equity promises?',
 cap_mg='Thudakkathil sahayeechavarkku nalkiya share promises ezhuthi tayaraakki approve cheyyanam. Ningalude company-il ezhuthiya rekhakal undo?')

duo('ctd282', 'share_transfer', 'B', 'metro', 'കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്\nഅപ്ഡേറ്റ് ചെയ്തോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് അപ്ഡേറ്റ് ചെയ്തിട്ടുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ക്യാപ് ടേബിൾ മാത്രം പോരെ അതിന്?'), ('A', 'A', 'പോരാ, രജിസ്റ്ററിലെ വിവരവും ക്യാപ് ടേബിളും ഒത്തുപോകണം.'), ('V', 'wide', 'ഓഹരി വിവരങ്ങൾ എല്ലാ രേഖകളിലും ഒന്നാകണം.')],
 'രജിസ്റ്ററും ക്യാപ് ടേബിളും\nഒന്നായി സൂക്ഷിക്കൂ', topics.CTAS['cap'][1], theme='new',
 cap_ml='കമ്പനിയുടെ സ്വന്തം ഓഹരി ഉടമകളുടെ ലിസ്റ്റാണ് രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്. ക്യാപ് ടേബിളിലെ വിവരങ്ങളും ഇതും തമ്മിൽ കൃത്യമായി ഒത്തുപോകണം. നിങ്ങളുടെ രജിസ്റ്റർ അപ്ഡേറ്റഡ് ആണോ?',
 cap_en="The register of members is the company's official list of shareholders. The cap table must strictly match this register. Are your share records updated?",
 cap_mg='Company-yude register of members-um cap table-um ottupokanam. Share details ellam correct aano?')

duo('ctd283', 'demat_due', 'A', 'rooftop', 'പ്രൈവറ്റ് കമ്പനികളുടെ ഡീമാറ്റ്\nനിർബന്ധമാണോ എന്ന് അറിയാമോ?', [('A', 'wide', 'ശ്യാമേ, പ്രൈവറ്റ് കമ്പനികളുടെ ഡീമാറ്റ് ചെയ്യാനുള്ള തീയതി നീട്ടിയോ?'), ('V', 'V', 'ആര്യേ, അതെ, ചെറുകിട കമ്പനികൾ അല്ലാത്തവയ്ക്ക് 2025 ജൂൺ 30 വരെ സമയമുണ്ട്.'), ('A', 'A', 'പുതിയ ഓഹരി നൽകുന്നതിന് മുൻപ് ഡീമാറ്റ് ചെയ്യണോ?'), ('V', 'wide', 'അതെ, പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഓഹരികൾ ഡീമാറ്റ് ചെയ്യണം.')],
 'ഡീമാറ്റ് ചട്ടങ്ങൾ\nകൃത്യമായി പാലിക്കൂ', topics.CTAS['cap'][1], theme='faq',
 cap_ml='ചെറുകിട കമ്പനികൾ ഒഴികെയുള്ള പ്രൈവറ്റ് കമ്പനികൾക്ക് ഓഹരികൾ ഡീമാറ്റ് ചെയ്യാനുള്ള സമയം 2025 ജൂൺ 30 വരെ നീട്ടിയിട്ടുണ്ട്. പുതിയ ഓഹരികൾ നൽകുന്നതിന് മുൻപ് പ്രൊമോട്ടർമാരുടെ ഓഹരികൾ ഡീമാറ്റ് ചെയ്യണം. നിങ്ങളുടെ കമ്പനി ഇതിൽ പെടുന്നുണ്ടോ?',
 cap_en='Private companies other than small companies must demat shares, with the deadline extended to 30 June 2025. Promoters must demat holdings before fresh issues. Have you checked your demat status?',
 cap_mg='Small companies allatha private limited company-kalkku demat cheyyaan 2025 June 30 vare samayam undu. Ningalude shares demat cheytho?')

duo('ctd284', 'pre_round', 'A', 'classroom', 'പുതിയ ഫണ്ടിങ് റൗണ്ട്\nനിങ്ങളുടെ ഓഹരി കുറയ്ക്കുമോ?', [('A', 'wide', 'ആദർശേ, പുതിയ ഫണ്ടിങ് റൗണ്ട് വരുമ്പോൾ ഓഹരി ശതമാനം കുറയുമോ?'), ('V', 'V', 'നിമ്മീ, അതെ, ഡൈല്യൂഷൻ കാരണം നിലവിലെ ഉടമസ്ഥരുടെ ശതമാനം കുറയും.'), ('A', 'A', 'പുതിയ ഓഹരി ഇറക്കുമ്പോൾ എല്ലാവരുടെയും വിഹിതം മാറുമോ?'), ('V', 'wide', 'അതെ, ക്യാപ് ടേബിളിൽ മാറ്റങ്ങൾ കൃത്യമായി കാണിക്കണം.')],
 'ഈ വിവരം പുതിയ ബിസിനസ്\nതുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഓരോ പുതിയ റൗണ്ട് ഫണ്ടിങ് വരുമ്പോഴും പുതിയ ഓഹരികൾ നൽകുന്നതിനാൽ നിലവിലുള്ളവരുടെ ഓഹരി ശതമാനം കുറയും. ഇതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en="Each new funding round dilutes existing shareholders' percentage as new shares are issued. Send this video to a friend who is starting a business!",
 cap_mg='Puthiya funding round varumpol existing shareholders-inte share percentage kurayum. Puthiya business thudangunna ningalude koottukaaranu ithu ayachu kodukkoo!')
