# IEC tips 06 (1 Dec, 16:17 run): import clearance tips (anti-dumping check, BIS QCO check, landed-cost sheet), duo3d scenes, theme="tip".
# Facts only from topics.FACTS_IEC (IMPORT CLEARANCE). No duty rates, no fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('iet022', 'importer', 'A', 'cafe', 'ഒരേ തുണി.\nരണ്ട് രാജ്യം.\nഡ്യൂട്ടി വേറെ', [
 ('A', 'wide', 'ഇർഫാനേ, ഒരേ തുണി രണ്ട് രാജ്യത്ത് നിന്ന് കിട്ടും. ഡ്യൂട്ടി ഒന്ന് തന്നെയല്ലേ?'),
 ('V', 'V', 'ജോബീ, എപ്പോഴും അല്ല. ചില സാധനങ്ങൾ ചില രാജ്യങ്ങളിൽ നിന്ന് വരുമ്പോൾ ആന്റി ഡംപിംഗ് ഡ്യൂട്ടി കൂടി ഉണ്ട്.'),
 ('A', 'A', 'അതെന്താ?'),
 ('V', 'V', 'അസാധാരണമായി കുറഞ്ഞ നിരക്കിൽ വരുന്ന ഇറക്കുമതിക്ക് സർക്കാർ ചുമത്തുന്ന അധിക ഡ്യൂട്ടി. സപ്ലയറെ ഉറപ്പിക്കും മുമ്പ് ചെക്ക് ചെയ്യൂ.'),
 ('A', 'wide', 'സപ്ലയറുടെ രാജ്യവും കണക്കിൽ.'),
 ('V', 'wide', 'രാജ്യം മാറിയാൽ ഡ്യൂട്ടി മാറാം.')],
 'രാജ്യം മാറിയാൽ\nഡ്യൂട്ടി മാറാം', topics.CTA_IEC, theme='tip', names=('ജോബി', 'ഇർഫാൻ'),
 cap_ml='ആന്റി ഡംപിംഗ് ഡ്യൂട്ടി എന്നാൽ അസാധാരണമായി കുറഞ്ഞ നിരക്കിൽ വരുന്ന ചില ഇറക്കുമതികൾക്ക് ചുമത്തുന്ന അധിക ഡ്യൂട്ടി. ഇത് ഉൽപ്പന്നവും ഏത് രാജ്യത്ത് നിന്ന് എന്നതും അനുസരിച്ചാണ്. സപ്ലയറെ ഉറപ്പിക്കും മുമ്പ് നോക്കൂ. നിങ്ങൾ ഇത് ചെക്ക് ചെയ്തോ?',
 cap_en='Anti-dumping duty is an extra duty on certain imports that come in at unusually low rates. It depends on the product and the country it comes from. Check it before you fix your supplier. Did you check?',
 cap_mg='Anti dumping duty ennaal asaadhaaranamaayi kuranja nirakkil varunna chila irakkumathikalkku chumathunna adhika duty. Ithu ulpannavum ethu raajyathu ninnu ennathum anusarichaanu. Supplier-e urappikkum mumbu nokkoo. Ningal ithu check cheytho?')

duo('iet023', 'importer', 'B', 'classroom', 'കഴിഞ്ഞ വർഷം\nഓക്കെ ആയിരുന്നു.\nഈ വർഷം?', [
 ('A', 'wide', 'ഗോകുലേ, കഴിഞ്ഞ വർഷം ഇതേ നൂൽ ഇറക്കി, ഒരു പ്രശ്നവും ഇല്ലായിരുന്നു. ഇത്തവണയും അങ്ങനെ തന്നെ.'),
 ('V', 'V', 'ശ്വേതേ, ചില സാധനങ്ങൾക്ക് BIS ഗുണനിലവാര ഉത്തരവ് ഉണ്ട്, അതായത് ഇന്ത്യൻ നിലവാര സർട്ടിഫിക്കേഷൻ നിർബന്ധം.'),
 ('A', 'A', 'അത് എന്റെ നൂലിന് ബാധകമാണോ?'),
 ('V', 'V', 'ചില പോളിയസ്റ്റർ നൂലുകൾ ആ ലിസ്റ്റിലുണ്ട്. ലിസ്റ്റ് ഇടയ്ക്ക് മാറും, അതുകൊണ്ട് ഓരോ ഓർഡറിന്റെ സമയത്തും നോക്കണം.'),
 ('A', 'wide', 'പഴയ ഓക്കെ പുതിയ ഓക്കെ അല്ല.'),
 ('V', 'wide', 'ഓരോ ഓർഡറിനും പുതിയ ചെക്ക്.')],
 'ഓരോ ഓർഡറിനും\nപുതിയ ചെക്ക്', topics.CTA_IEC, theme='tip', names=('ശ്വേത', 'ഗോകുൽ'),
 cap_ml='BIS ഗുണനിലവാര ഉത്തരവ് (QCO) ഉള്ള സാധനങ്ങൾക്ക് ഇന്ത്യൻ നിലവാര സർട്ടിഫിക്കേഷൻ നിർബന്ധമാണ്; ചില പോളിയസ്റ്റർ നൂലുകൾ പോലുള്ള ടെക്സ്റ്റൈൽ ഇനങ്ങളും ഉണ്ട്. ലിസ്റ്റ് ഇടയ്ക്ക് മാറുന്നു, അതുകൊണ്ട് ഓരോ ഓർഡറിന്റെ സമയത്തും നോക്കൂ. നിങ്ങളുടെ സാധനം ലിസ്റ്റിലുണ്ടോ?',
 cap_en="Goods covered by a BIS Quality Control Order (QCO) need Indian standards certification; some textile items such as certain polyester yarns are covered. The list changes often, so check it every time you order. Is your product on it?",
 cap_mg='BIS gunanilavaara uthharavu (QCO) ulla saadhanangalkku Indian nilavaara certification nirbandhamaanu; chila polyester noolukal polulla textile inangalum undu. List idaykku maarunnu, athukondu oro order-inte samayathum nokkoo. Ningalude saadhanam list-il undo?')

duo('iet024', 'first_import', 'A', 'kitchen', 'ഒരു പേജ്.\nഏഴ് വരി.\nഓർഡറിന് മുമ്പ്', [
 ('A', 'wide', 'നൗഷാദേ, ഓർഡറിന് മുമ്പ് മൊത്തം ചെലവ് എങ്ങനെ എഴുതണം?'),
 ('V', 'V', 'സുമയ്യാ, ഒരു പേജിൽ വരികൾ: സാധനത്തിന്റെ തുക, ഫ്രൈറ്റും ഇൻഷുറൻസും, കസ്റ്റംസ് ഡ്യൂട്ടി, അതിന്റെ സർചെലവ്.'),
 ('A', 'A', 'പിന്നെ?'),
 ('V', 'V', 'IGST, അതായത് ഇറക്കുമതിക്കുള്ള GST. ഉണ്ടെങ്കിൽ ആന്റി ഡംപിംഗ് ഡ്യൂട്ടി. ബ്രോക്കർ, പോർട്ട്, ലോറി.'),
 ('A', 'wide', 'IGST ക്രെഡിറ്റ് കിട്ടുമെങ്കിൽ അത് വേറെ കോളത്തിൽ.'),
 ('V', 'wide', 'ഒരു പേജ്, പിന്നെ ഓർഡർ.')],
 'ഒരു പേജ്,\nപിന്നെ ഓർഡർ', topics.CTA_IEC, theme='tip', names=('സുമയ്യ', 'നൗഷാദ്'),
 cap_ml='ഓർഡറിന് മുമ്പ് ഒരു പേജ് കണക്ക്: സാധനത്തിന്റെ തുക, ഫ്രൈറ്റ്, ഇൻഷുറൻസ്, അടിസ്ഥാന കസ്റ്റംസ് ഡ്യൂട്ടി, സോഷ്യൽ വെൽഫെയർ സർചെലവ്, IGST (ഇറക്കുമതിക്കുള്ള GST), ബാധകമെങ്കിൽ ആന്റി ഡംപിംഗ് ഡ്യൂട്ടി, ബ്രോക്കർ, പോർട്ട്, ലോറി. നിരക്കുകൾ HS കോഡ് അനുസരിച്ച്. നിങ്ങളുടെ പേജ് റെഡിയാണോ?',
 cap_en="One page before you order: goods value, freight, insurance, basic customs duty, Social Welfare Surcharge, IGST (GST on imports), any anti-dumping duty, broker, port and transport. Rates depend on the HS code. Is your page ready?",
 cap_mg='Order-inu mumbu oru page kanakku: saadhanathinte thuka, freight, insurance, basic customs duty, social welfare surcharge, IGST (import-inulla GST), baadhakamenkil anti dumping duty, broker, port, lorry. Nirakkukal HS code anusarichu. Ningalude page ready aano?')
