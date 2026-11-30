# b2b tips 01 (30 Nov, 19:17 run), theme="tip". Facts only from topics.FACTS_B2B; general information, not legal advice.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('bzt001', 'first_b2b_client', 'A', 'canteen', 'ഡീലിന് മുമ്പ്\nമൂന്ന്\nചെക്ക്', [('A', 'wide', 'അമലേ, പുതിയ ഒരു കമ്പനി വലിയ ഓർഡർ ഓഫർ ചെയ്യുന്നു. എന്ത് നോക്കണം?'), ('V', 'V', 'ആതിരേ, മൂന്ന് ചെക്ക്: GST പോർട്ടലിൽ അവരുടെ GSTIN, MCA സൈറ്റിൽ കമ്പനി വിവരം, പിന്നെ അവരുമായി ജോലി ചെയ്തവരോട് ഒരു വിളി.'), ('A', 'A', 'അത്രയും വേണോ?'), ('V', 'V', 'ഇരുപത് മിനിറ്റ് മതി. പിന്നീടുള്ള മാസങ്ങളുടെ ടെൻഷൻ ഒഴിവാകും.'), ('A', 'wide', 'നോക്കി, പിന്നെ ഒപ്പ്.'), ('V', 'wide', 'അതാണ് ക്രമം.')],
 'നോക്കി,\nപിന്നെ ഒപ്പ്', topics.CTA_DEAL, theme='tip',
 cap_ml='ടിപ്പ്: പുതിയ ബിസിനസുമായി ഡീലിന് മുമ്പ് മൂന്ന് ചെക്ക്: GST പോർട്ടലിലെ ടാക്സ്പെയർ സെർച്ചിൽ GSTIN, MCA പോർട്ടലിൽ കമ്പനി / LLP വിവരം, അവരുമായി ജോലി ചെയ്തവരോട് ഒരു വിളി. നിങ്ങൾ ഏതൊക്കെ ചെയ്യാറുണ്ട്?',
 cap_en="Tip: three checks before a deal with a new business: their GSTIN on the GST portal's taxpayer search, company / LLP details on the MCA portal, and a call to someone who's worked with them. Which do you do?",
 cap_mg='Tip: puthiya business-umaayi deal-inu mumpu moonnu check: GST portal-ile taxpayer search-il GSTIN, MCA portal-il company / LLP vivaram, avarumaayi joli cheythavarodu oru vili. Ningal ethokke cheyyaarundu?')

duo('bzt002', 'collab_deal', 'B', 'rooftop', 'വാട്ട്‌സ്ആപ്പിൽ\nസമ്മതിച്ചു.\nഇനി?', [('A', 'wide', 'ശ്യാമേ, കൊളാബിന് അവർ വാട്ട്‌സ്ആപ്പിൽ ഓക്കെ പറഞ്ഞു. ഇനി തുടങ്ങാമോ?'), ('V', 'V', 'ആര്യേ, ആദ്യം ഒരു പേജിൽ എഴുത്: ആര് എന്ത് ചെയ്യും, ആര് എന്ത് മുടക്കും, ആര് ബിൽ ചെയ്യും, ലാഭം എങ്ങനെ പങ്കിടും.'), ('A', 'A', 'ഒരാൾ പിന്മാറിയാലോ?'), ('V', 'V', 'അതും എഴുതണം. പിന്നെ രണ്ടുപേരും ഒപ്പിടണം.'), ('A', 'wide', 'വാട്ട്‌സ്ആപ്പ് ഓക്കെ ഒരു തുടക്കം.'), ('V', 'wide', 'ഒപ്പാണ് ഡീൽ.')],
 'വാട്ട്‌സ്ആപ്പ് ഓക്കെ\nഡീൽ അല്ല', topics.CTA_MOU, theme='tip',
 cap_ml='ടിപ്പ്: കൊളാബിന് വാട്ട്‌സ്ആപ്പിൽ ഓക്കെ കിട്ടിയാൽ ഒരു പേജിൽ എഴുതി ഒപ്പിടൂ: ആര് എന്ത് ചെയ്യും, എന്ത് മുടക്കും, ആര് കസ്റ്റമർക്ക് ബിൽ ചെയ്യും, ലാഭം എങ്ങനെ കണക്കാക്കി പങ്കിടും, ഒരാൾ പിന്മാറിയാൽ എന്ത്. നിങ്ങളുടെ കൊളാബ് എഴുതിയതാണോ?',
 cap_en="Tip: when a collab gets a WhatsApp OK, put it on one signed page: who does what, who invests what, who invoices the customer, how profit is worked out and split, and what happens if one side leaves. Is your collab in writing?",
 cap_mg='Tip: collab-inu WhatsApp-il okay kittiyaal oru page-il ezhuthi oppidu: aaru enthu cheyyum, enthu mudakkum, aaru customer-kku bill cheyyum, laabham engane kanakkaakki pankidum, oraal pinmaariyaal enthu. Ningalude collab ezhuthiyathaano?')

duo('bzt003', 'distributor_deal', 'A', 'railway', 'എക്സ്ക്ലൂസീവ്\nകൊടുക്കും മുമ്പ്', [('A', 'wide', 'ദിനേശേ, ഒരു ഡിസ്ട്രിബ്യൂട്ടർ ജില്ല മുഴുവൻ എക്സ്ക്ലൂസീവ് ചോദിക്കുന്നു.'), ('V', 'V', 'ഷീബേ, കൊടുക്കാം, പക്ഷേ രണ്ട് വ്യവസ്ഥ: ഒരു കാലാവധി, പിന്നെ ഒരു വിൽപ്പന ടാർഗറ്റ്.'), ('A', 'A', 'ടാർഗറ്റ് എത്തിയില്ലെങ്കിൽ?'), ('V', 'V', 'എക്സ്ക്ലൂസീവ് അവസാനിക്കും എന്ന് കരാറിൽ എഴുതണം. ഇല്ലെങ്കിൽ ആ ജില്ല വർഷങ്ങളോളം പൂട്ടിപ്പോകും.'), ('A', 'wide', 'കാലാവധി, ടാർഗറ്റ്, എക്സിറ്റ്.'), ('V', 'wide', 'മൂന്നും എഴുതി.')],
 'കാലാവധി,\nടാർഗറ്റ്, എക്സിറ്റ്', topics.CTA_DEAL, theme='tip',
 cap_ml='ടിപ്പ്: എക്സ്ക്ലൂസീവ് അവകാശം കൊടുക്കുന്നെങ്കിൽ ഒരു കാലാവധിയും വിൽപ്പന ടാർഗറ്റും വെക്കൂ; ടാർഗറ്റ് എത്തിയില്ലെങ്കിൽ എക്സ്ക്ലൂസീവ് അവസാനിക്കും എന്ന് കരാറിൽ എഴുതൂ. ഇത് പൊതുവായ വിവരം മാത്രം. ആരെങ്കിലും നിങ്ങളോട് എക്സ്ക്ലൂസീവ് ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en="Tip: if you give exclusivity, set a time limit and a sales target, and write that exclusivity ends if the target is missed. General information only. Has anyone asked you for exclusivity?",
 cap_mg='Tip: exclusive avakaasham kodukkunnenkil oru kaalaavadhiyum vilppana target-um vekku; target ethiyillenkil exclusive avasaanikkum ennu karaaril ezhuthu. Ithu pothuvaaya vivaram maathram. Aarenkilum ningalodu exclusive chodichittundo?')

duo('bzt004', 'corporate_vendor', 'B', 'airport', 'ഡെലിവറി\nവൈകിയാൽ\nഎന്ത്?', [('A', 'wide', 'റഫീഖേ, കമ്പനി കരാറിൽ ഡെലിവറി വൈകിയാൽ പിഴ എന്ന് മാത്രം ഉണ്ട്. അവർ വൈകിച്ചാലോ?'), ('V', 'V', 'ഷമീറേ, അവരുടെ ഭാഗത്തെ കാര്യങ്ങളും എഴുതണം: അവർ വിവരങ്ങളോ അപ്രൂവലോ വൈകിച്ചാൽ നിന്റെ തീയതിയും നീളും എന്ന്.'), ('A', 'A', 'അത് ചോദിക്കാമോ?'), ('V', 'V', 'ചോദിക്കാം. ഒപ്പിടും മുമ്പാണ് ചോദിക്കേണ്ടത്. വലിയ കരാർ ഒരു വക്കീലിനെയും കാണിക്ക്.'), ('A', 'wide', 'വൈകലിന് രണ്ട് വശം.'), ('V', 'wide', 'രണ്ടും എഴുതണം.')],
 'വൈകലിന്\nരണ്ട് വശം', topics.CTA_MOU, theme='tip',
 cap_ml='ടിപ്പ്: ഡെലിവറി വൈകിയാൽ എന്ത് എന്ന് കരാറിൽ ഉണ്ടെങ്കിൽ, വാങ്ങുന്നയാൾ വിവരങ്ങളോ അപ്രൂവലോ വൈകിച്ചാൽ നിങ്ങളുടെ തീയതിയും നീളും എന്നും എഴുതിക്കൂ. ഒപ്പിടും മുമ്പ് ചോദിക്കൂ; ഇത് നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ ഇത് ഉണ്ടോ?',
 cap_en="Tip: if your agreement says what happens when you deliver late, also write that your dates move if the buyer delays information or approvals. Ask before signing; this isn't legal advice. Does your agreement have it?",
 cap_mg='Tip: delivery vaikiyaal enthu ennu karaaril undenkil, vaangunnayaal vivarangalo approval-o vaikichaal ningalude theeyathiyum neelum ennum ezhuthikku. Oppidum mumpu chodikku; ithu niyamopadeshamalla. Ningalude karaaril ithu undo?')
