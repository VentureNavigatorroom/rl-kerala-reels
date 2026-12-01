# jobsafe batch 01 (1 Dec night): 2 3D reels (one job-seeker side, one employer side). Facts only from topics.FACTS_JOBSAFE. No company names.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('jsd001', 'job_seeker', 'A', 'office', 'ജോലി കിട്ടാൻ\nആദ്യം\nപണം അടയ്ക്കണം?', [('A', 'wide', 'രാഹുലേ, ഒരു ജോലി ഓഫർ വന്നു. പക്ഷേ ജോയിൻ ചെയ്യും മുമ്പ് ട്രെയിനിംഗിന് പണം അടയ്ക്കണം എന്ന്.'), ('V', 'V', 'നേഹ, ആ കമ്പനിയുടെ വിവരങ്ങൾ പരിശോധിച്ചോ?'), ('A', 'A', 'ഒരു വാട്സ്ആപ്പ് നമ്പർ മാത്രമേ ഉള്ളൂ.'), ('V', 'V', 'ജോലി കിട്ടാൻ പണം ചോദിക്കുന്നത് വലിയ റെഡ് ഫ്ലാഗ്. കമ്പനിയും ഓഫീസും പരിശോധിക്ക്. തിരക്കുകൂട്ടിയാലും സൂക്ഷിക്ക്.'), ('A', 'wide', 'പണം കൊടുക്കും മുമ്പ് പരിശോധന.'), ('V', 'wide', 'അതെ.')],
 'പണം കൊടുക്കും\nമുമ്പ് പരിശോധന', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ജോലി കിട്ടാൻ ആദ്യം പണം അടയ്ക്കാൻ പറഞ്ഞാൽ സൂക്ഷിക്കുക. കമ്പനി രജിസ്ട്രേഷനും ഓഫീസും പരിശോധിക്കൂ; വാട്സ്ആപ്പ് നമ്പർ മാത്രം പോരാ. ഇന്ന് തന്നെ ഒപ്പിടണം എന്ന തിരക്കും ഒരു സൂചനയാണ്. നിങ്ങൾക്ക് ഇങ്ങനെ ഒരു ഓഫർ വന്നിട്ടുണ്ടോ?',
 cap_en="If you're asked to pay money to get a job, be careful. Check the company's registration and office; a WhatsApp number alone isn't enough. Pressure to sign the same day is another warning sign. Have you seen an offer like this?",
 cap_mg='Joli kittaan aadyam panam adaykkaan paranjaal sookshikkuka. Company registration-um office-um parishodhikku; WhatsApp number maathram poraa. Innu thanne oppidanam enna thirakkum oru soochanayaanu. Ningalkku ingane oru offer vannittundo?')

duo('jsd002', 'employer_fix', 'B', 'metro', 'ബേസിക് കുറച്ചാൽ\nPF കുറയും\nഎന്ന് വിചാരിച്ചു', [('A', 'wide', 'കിരണേ, സ്റ്റാഫിന്റെ ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടി. PF ലാഭിക്കാം എന്ന് ഒരാൾ പറഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, പുതിയ ലേബർ കോഡിൽ അത് നടക്കില്ല.'), ('A', 'A', 'എന്തുകൊണ്ട്?'), ('V', 'V', 'അലവൻസ് ശമ്പളത്തിന്റെ 50%-ൽ കൂടിയാൽ ബാക്കി വേജസിൽ കൂട്ടും. തെറ്റായ ഘടന പിന്നീട് PF കുടിശ്ശികയും തർക്കവും ആകാം.'), ('A', 'wide', 'ആദ്യമേ ശരിയായ ഘടന.'), ('V', 'wide', 'രണ്ട് പേർക്കും സുരക്ഷ.')],
 'ശരിയായ ഘടന,\nരണ്ട് പേർക്കും സുരക്ഷ', topics.CTA_PFCHECK, theme='faq',
 cap_ml='ബേസിക് കുറച്ച് അലവൻസ് കൂട്ടി PF കുറയ്ക്കാം എന്നത് പുതിയ ലേബർ കോഡിൽ നടക്കില്ല: അലവൻസ് ശമ്പളത്തിന്റെ 50%-ൽ കൂടിയാൽ ബാക്കി വേജസിൽ കൂട്ടും. തെറ്റായ ഘടന പിന്നീട് കുടിശ്ശികയും തർക്കവുമാകാം. നിങ്ങളുടെ ശമ്പള ഘടന പുതിയ നിയമം അനുസരിച്ചാണോ?',
 cap_en="Cutting basic pay and raising allowances to lower PF doesn't work under the Labour Codes: allowances above 50% of pay are added back to wages. A wrong salary structure can turn into PF dues and disputes later. Does your salary structure follow the new rules?",
 cap_mg='Basic kurachu allowance kootti PF kuraykkaam ennathu puthiya labour code-il nadakkilla: allowance shambalathinte 50%-il koodiyaal baakki wages-il koottum. Thettaaya ghadana pinneedu kudishikayum tharkkavumaakaam. Ningalude shambala ghadana puthiya niyamam anusarichaano?')
