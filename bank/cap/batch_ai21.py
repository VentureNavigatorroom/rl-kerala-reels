# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd210', 'pre_round', 'B', 'office', 'ക്യാപ് ടേബിൾ എന്നാൽ \n വെറും ഒരു \n എക്സൽ ഷീറ്റ് ആണോ?', [('A', 'wide', 'രാഹുലേ, ക്യാപ് ടേബിൾ കയ്യിലുണ്ട് പക്ഷെ ഇൻവെസ്റ്റർക്ക് അത് മാത്രം പോരാ എന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹ, അതെന്താ? ആർക്കൊക്കെ എത്ര ഓഹരി ഉണ്ടെന്ന് അതിൽ കൃത്യമായി എഴുതിയിട്ടുണ്ടല്ലോ?'), ('A', 'A', 'കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായി ഈ കണക്ക് ഒത്തുനോക്കാൻ അവർ ആവശ്യപ്പെടും.'), ('V', 'wide', 'ഓഹരി ഉടമകളുടെ ഔദ്യോഗിക പട്ടികയും ക്യാപ് ടേബിളും എപ്പോഴും ഒന്നായിരിക്കണം.')],
 'രേഖകൾ കൃത്യമാക്കൂ \n നിക്ഷേപം നേടൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ കമ്പനിയുടെ ക്യാപ് ടേബിൾ വെറുമൊരു എക്സൽ ഷീറ്റ് മാത്രമല്ല. അത് കമ്പനിയുടെ ഔദ്യോഗിക രജിസ്റ്ററുകളുമായി ഒത്തുപോകുന്നുണ്ടോ? നിക്ഷേപകർ ആദ്യം പരിശോധിക്കുന്നത് ഇതാണ്.',
 cap_en="Your cap table is more than just an Excel sheet. Does it match your company's official registers? Investors check this first during due diligence.",
 cap_mg='Ningalude companyude cap table verumoru excel sheet mathramalla. Athu official registerumayi match akunundo? Investors ithu adhyam check cheyyum.')

duo('ctd211', 'share_transfer', 'A', 'rooftop', 'ഓഹരി കൈമാറ്റം \n കഴിഞ്ഞാൽ ROC \n അറിയിക്കേണ്ടതുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, രണ്ട് പേർ തമ്മിൽ ഓഹരി കൈമാറി പക്ഷെ ROC പോർട്ടലിൽ പഴയ പേരാണല്ലോ.'), ('V', 'V', 'ആര്യേ, അത് മാറ്റാൻ ഫോം PAS-3 നൽകിയാൽ മതിയോ അതോ വേറെ എന്തെങ്കിലും വേണോ?'), ('A', 'A', 'ഓഹരികൾ അലോട്ട് ചെയ്യുമ്പോഴാണ് PAS-3 നൽകുന്നത്. കൈമാറ്റം രജിസ്റ്ററിൽ രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'കൈമാറ്റത്തിന് ശേഷം വാർഷിക റിട്ടേണിലൂടെയാണ് പുതിയ ഉടമകളുടെ വിവരം നൽകുന്നത്.')],
 'കൃത്യസമയത്ത് ഫയൽ ചെയ്യൂ \n പിഴ ഒഴിവാക്കൂ', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഓഹരികൾ കൈമാറ്റം ചെയ്യുമ്പോൾ അത് കമ്പനിയുടെ രജിസ്റ്ററിൽ കൃത്യമായി രേഖപ്പെടുത്തണം. പുതിയ ഷെയറുകൾ നൽകുമ്പോൾ മാത്രമാണ് PAS-3 നൽകേണ്ടത്. നിങ്ങളുടെ ഓഹരി കൈമാറ്റം നിയമപരമാണോ?',
 cap_en='Share transfers must be properly recorded in the company register. Form PAS-3 is only for new allotments. Is your share transfer legally documented?',
 cap_mg='Share transfer cheyyumbol athu registeril rekhappeduthanam. Puthiya shares nalkumbol mathramanu PAS-3 vendathu. Ningalude share transfer legal aano?')

duo('ctd213', 'messy_shares', 'A', 'library', 'വാക്ക് കൊടുത്ത \n ഓഹരികൾ പിന്നീട് \n തലവേദനയാകുമോ?', [('A', 'wide', 'അനൂപേ, സഹായിച്ച സുഹൃത്തിന് അഞ്ച് ശതമാനം ഓഹരി നൽകാമെന്ന് വാക്കുകൊടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ക്യാപ് ടേബിളിൽ എഴുതിയിട്ടുണ്ടോ അതോ വെറുതെ പറഞ്ഞതാണോ?'), ('A', 'A', 'വാക്കുകൾക്ക് നിയമസാധുതയില്ല. കൃത്യമായി എഴുതി ബോർഡ് അംഗീകാരം വാങ്ങണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഭാവിയിൽ നിക്ഷേപം വരുമ്പോൾ വലിയ തർക്കങ്ങൾക്ക് അത് കാരണമാകും.')],
 'വാക്കിലല്ല രേഖയിലാണ് \n ബിസിനസ്സ്', topics.CTAS['cap'][0], theme='crm',
 cap_ml='തുടക്കത്തിൽ സഹായിക്കുന്നവർക്ക് ഓഹരി നൽകാമെന്ന് വാക്ക് കൊടുക്കുന്നത് പതിവാണ്. എന്നാൽ ഇത് കൃത്യമായി രേഖപ്പെടുത്തിയില്ലെങ്കിൽ പിന്നീട് വലിയ ബുദ്ധിമുട്ടാകും. നിങ്ങളുടെ ഓഹരി പങ്കാളിത്തം കൃത്യമാണോ?',
 cap_en='Verbal promises of shares to early helpers can lead to major disputes later. Ensure all share commitments are properly documented and approved. Are your share records clear?',
 cap_mg='Thudakkathil sahayikkunnavarkku share nalkamennu vaakku kodukkunnathu pathivannu. Pakshe ithu rekhappeduthiyillel pani kittum. Ningalude share records clear aano?')

duo('ctd214', 'founder_split', 'B', 'beach', 'നിക്ഷേപം വരുമ്പോൾ \n നിങ്ങളുടെ ഓഹരി \n ശതമാനം കുറയുമോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ ഇൻവെസ്റ്റർ വരുമ്പോൾ എന്റെ കയ്യിലുള്ള അൻപത് ശതമാനം കുറയുമോ?'), ('V', 'V', 'ദിവ്യേ, അതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്. പുതിയ ഓഹരി ഇറക്കുമ്പോൾ ഇത് സംഭവിക്കും.'), ('A', 'A', 'അപ്പോൾ എന്റെ ഓഹരിയുടെ മൂല്യം കുറയുകയാണോ ചെയ്യുന്നത്?'), ('V', 'wide', 'ശതമാനം കുറഞ്ഞാലും കമ്പനിയുടെ ആകെ മൂല്യം കൂടുന്നതിനാൽ ലാഭം കൂടാം.')],
 'ഡൈല്യൂഷൻ എന്നാൽ \n വളർച്ചയുടെ ഭാഗം', topics.CTAS['cap'][1], theme='faq',
 cap_ml='പുതിയ നിക്ഷേപ റൗണ്ടുകൾ നടക്കുമ്പോൾ നിലവിലുള്ള ഉടമകളുടെ ഓഹരി ശതമാനം കുറയുന്നതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് വിളിക്കുന്നത്. ഇത് കമ്പനിയുടെ വളർച്ചയ്ക്ക് ആവശ്യമാണ്. നിങ്ങൾക്ക് ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="Dilution happens when new shares are issued during funding rounds, reducing existing owners' percentage. It is a natural part of growth. Want to know more?",
 cap_mg='Puthiya investment varumbol shares kurayunnathineyanu dilution ennu vilikkunnathu. Athu companyude valarchakku avashyamannu. Ningalkku ithinekurichu kooduthal ariyanamo?')

duo('ctd215', 'pre_round', 'A', 'classroom', 'ഇൻവെസ്റ്റർ വരുന്നു \n ക്യാപ് ടേബിളിൽ \n തെറ്റുകൾ ഉണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഡ്യൂ ഡിലിജൻസ് തുടങ്ങിയപ്പോൾ ക്യാപ് ടേബിളും രേഖകളും തമ്മിൽ പൊരുത്തമില്ല.'), ('V', 'V', 'നിമ്മീ, അതെങ്ങനെ സംഭവിച്ചു? ROC ഫയലിംഗുകൾ എല്ലാം കൃത്യമായി ചെയ്തതല്ലേ?'), ('A', 'A', 'ഓരോ തവണ ഓഹരി നൽകുമ്പോഴും PAS-3 ഫയൽ ചെയ്യാനും രജിസ്റ്ററിൽ മാറ്റാനും മറന്നു.'), ('V', 'wide', 'ഈ പൊരുത്തക്കേടുകൾ കണ്ടാൽ ഇൻവെസ്റ്റർ പിന്മാറാൻ സാധ്യതയുണ്ട്.')],
 'ഈ വിവരം പങ്കാളിയോട് \n പറയൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='നിക്ഷേപം സ്വീകരിക്കുന്നതിന് മുമ്പ് നിങ്ങളുടെ ക്യാപ് ടേബിളും കമ്പനി രേഖകളും ഒത്തുനോക്കേണ്ടത് അത്യാവശ്യമാണ്. ചെറിയ തെറ്റുകൾ പോലും നിക്ഷേപകരെ പിന്നോട്ട് വലിക്കും. ഇത് നിങ്ങളുടെ ബിസിനസ്സ് പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Mismatches between the cap table and official records are a major red flag for investors. Fix your records before starting due diligence. Send this to your business partner.',
 cap_mg='Investment varunnathinu mumbu cap table check cheyyanam. Cheriya thettukal polum prashnamakkam. Ithu ningalude business partner-ayyi share cheyyu.')
