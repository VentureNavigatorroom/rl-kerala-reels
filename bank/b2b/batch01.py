# b2b batch 01 (30 Nov): 3 3D reels. Facts only from topics.FACTS_B2B. No prices, no fees, no legal promises.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('bzd001', 'collab_deal', 'B', 'metro', 'കൊളാബിൽ\nആര് ഇൻവോയ്സ്\nചെയ്യും?', [('A', 'wide', 'കിരണേ, ഒരു ഇവന്റ് കമ്പനിയുമായി കൊളാബ് ചെയ്ത് ഒരു പ്രോജക്റ്റ് ചെയ്തു. ഇപ്പോൾ ലാഭം എങ്ങനെ പങ്കിടണം എന്ന് തർക്കം.'), ('V', 'V', 'അഞ്ജലീ, തുടങ്ങും മുമ്പ് എഴുതി വെച്ചിരുന്നോ?'), ('A', 'A', 'ഇല്ല, വാക്കാൽ പറഞ്ഞു.'), ('V', 'V', 'ആര് എന്ത് മുടക്കും, ആര് കസ്റ്റമർക്ക് ഇൻവോയ്സ് ചെയ്യും, ലാഭം എങ്ങനെ കണക്കാക്കും, ഒരാൾ പിന്മാറിയാൽ എന്ത്: ഇത് ആദ്യം എഴുതണം.'), ('A', 'wide', 'അടുത്ത കൊളാബിന് മുമ്പ് കരാർ.'), ('V', 'wide', 'സൗഹൃദം നിലനിൽക്കും.')],
 'ആദ്യം എഴുതൂ,\nപിന്നെ കൊളാബ്', topics.CTA_DEAL, theme='faq',
 cap_ml='മറ്റൊരു ബിസിനസുമായി കൊളാബ് ചെയ്യും മുമ്പ് എഴുതി ഉറപ്പിക്കൂ: ആര് എന്ത് മുടക്കും, ആര് കസ്റ്റമർക്ക് ഇൻവോയ്സ് ചെയ്യും, ലാഭം എങ്ങനെ കണക്കാക്കി പങ്കിടും, ഒരാൾ പിന്മാറിയാൽ എന്ത്. നിങ്ങളുടെ കൊളാബ് എഴുതി വെച്ചിട്ടുണ്ടോ?',
 cap_en='Before you collaborate with another business, put it in writing: who invests what, who invoices the customer, how profit is calculated and split, and what happens if one side leaves. Is your collaboration written down?',
 cap_mg='Mattoru business-umaayi collab cheyyum mumbu ezhuthi urappikku: aaru enthu mudakkum, aaru customer-kku invoice cheyyum, laabham engane kanakkaakki pankidum, oraal pinmaariyaal enthu. Ningalude collab ezhuthi vechittundo?')

duo('bzd002', 'distributor_deal', 'A', 'office', 'ഡിസ്ട്രിബ്യൂട്ടർ\nചോദിച്ചു:\nകേരളം മുഴുവൻ എനിക്ക്', [('A', 'wide', 'രാഹുലേ, ഒരു ഡിസ്ട്രിബ്യൂട്ടർ കേരളം മുഴുവൻ എക്സ്ക്ലൂസീവ് വേണമെന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹ, അയാൾ എത്ര കടകളിൽ എത്തിക്കും എന്ന് ഉറപ്പ് തരുന്നുണ്ടോ?'), ('A', 'A', 'ഇല്ല, പേര് മാത്രം.'), ('V', 'V', 'കുറച്ച് കാലത്തേക്ക്, ഒരു പ്രദേശത്ത്, എഴുതിയ ലക്ഷ്യങ്ങളോടെ മാത്രം. ലക്ഷ്യം എത്തിയില്ലെങ്കിൽ അവസാനിപ്പിക്കാം.'), ('A', 'wide', 'എക്സ്ക്ലൂസീവ് ഒരു സമ്മാനമല്ല.'), ('V', 'wide', 'വ്യവസ്ഥകളോടെ.')],
 'എക്സ്ക്ലൂസീവ്,\nവ്യവസ്ഥകളോടെ', topics.CTA_DEAL, theme='faq',
 cap_ml='ഒരു ഡിസ്ട്രിബ്യൂട്ടർക്കോ പങ്കാളിക്കോ എക്സ്ക്ലൂസീവ് അവകാശം കൊടുക്കുന്നെങ്കിൽ: കുറച്ച് കാലത്തേക്ക്, ഒരു പ്രദേശത്ത്, എഴുതിയ ലക്ഷ്യങ്ങളോടെ, ലക്ഷ്യം എത്തിയില്ലെങ്കിൽ അവസാനിപ്പിക്കാനുള്ള വ്യവസ്ഥയോടെ. നിങ്ങളുടെ കരാറിൽ ഇത് ഉണ്ടോ?',
 cap_en="If you give a distributor or partner exclusive rights, keep it time-limited and to one area, with written targets and a way to end it if targets aren't met. Does your agreement say this?",
 cap_mg='Oru distributor-kko pankaaliykko exclusive avakaasham kodukkunnenkil: kurachu kaalathekku, oru pradeshathu, ezhuthiya lakshyangalode, lakshyam ethiyillenkil avasaanippikkaanulla vyavasthayode. Ningalude karaaril ithu undo?')

duo('bzd003', 'first_b2b_client', 'B', 'metro', 'ജോലി തീർന്നു.\nഡിസൈൻ ആരുടേത്?', [('A', 'wide', 'കിരണേ, ക്ലയന്റിന് വേണ്ടി ഉണ്ടാക്കിയ സോഫ്റ്റ്വെയർ ഇനി മറ്റ് ക്ലയന്റുകൾക്കും വിൽക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, കരാറിൽ ഉടമസ്ഥതയെക്കുറിച്ച് എന്ത് എഴുതി?'), ('A', 'A', 'ഒന്നും എഴുതിയില്ല.'), ('V', 'V', 'അപ്പോൾ തർക്കമാകാം. ആര് ഉടമ, എന്ത് വീണ്ടും ഉപയോഗിക്കാം, രഹസ്യ വിവരങ്ങൾ എങ്ങനെ: ഇത് ഡീലിന് മുമ്പ് എഴുതണം.'), ('A', 'wide', 'IP ആദ്യം, ജോലി പിന്നെ.'), ('V', 'wide', 'അതെ.')],
 'ഉടമസ്ഥത\nആദ്യം എഴുതൂ', topics.CTA_DEAL, theme='faq',
 cap_ml='ഒരു കമ്പനിക്ക് വേണ്ടി ഉണ്ടാക്കുന്ന ഡിസൈൻ, കോഡ്, കണ്ടന്റ്: ആര് ഉടമ, നിങ്ങൾക്ക് എന്ത് വീണ്ടും ഉപയോഗിക്കാം, രഹസ്യ വിവരങ്ങൾ എങ്ങനെ സൂക്ഷിക്കും എന്ന് ഡീലിന് മുമ്പ് കരാറിൽ എഴുതൂ. നിങ്ങളുടെ കരാറിൽ IP എഴുതിയിട്ടുണ്ടോ?',
 cap_en='For designs, code or content you make for a company, write down before the deal who owns it, what you may reuse, and how confidential information is handled. Does your agreement cover IP?',
 cap_mg='Oru company-kku vendi undaakkunna design, code, content: aaru udama, ningalkku enthu veendum upayogikkaam, rahasya vivarangal engane sookshikkum ennu deal-inu mumbu karaaril ezhuthu. Ningalude karaaril IP ezhuthiyittundo?')
