# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd335', 'trader', 'A', 'office', 'രണ്ട് കട.\nരണ്ടും ഒരു പാൻ നമ്പർ.\nജി.എസ്.ടി വേേണോ?', [('A', 'wide', 'രാഹുലേ, രണ്ട് കടകൾ ഒരേ പാൻ നമ്പരിൽ നടത്തുമ്പോൾ.'), ('V', 'V', 'നേഹ, രണ്ടിൻ്റെയും വിറ്റുവരവ് കൂട്ടിയാണോ നോക്കുന്നത്?'), ('A', 'A', 'അതെ, ആകെ വിറ്റുവരവ് പരിധി കടന്നാൽ വേണം.'), ('V', 'wide', 'രണ്ട് കടയുടെയും ടേൺഓവർ ഒരുമിച്ച് കണക്കാക്കണം.')],
 'ആകെ വിറ്റുവരവ് നോക്കുക.\nനിയമം വ്യക്തമാണ്.', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ഒരേ പാനിൽ രണ്ട് കടകൾ നടത്തുമ്പോൾ ജി.എസ്.ടി പരിധി എങ്ങനെ കണക്കാക്കണമെന്ന് അറിയാമോ? ആകെ വിറ്റുവരവാണ് ഇതിൽ പ്രധാനം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് ബാധകമാണോ?',
 cap_en='How does GST turnover limit apply when running multiple shops under the same PAN? Check the aggregate turnover. Drop your thoughts below.',
 cap_mg='Ore panil randu kadakal nadathumbol GST paridhi engane kanakkanamennu ariamo? Aake vittuvaravanu ithil pradhaanam.')

duo('gd336', 'online_seller', 'A', 'home', 'ആമസോണിൽ വില്പന.\nആദ്യ സെയിൽസിൽ തന്നെ ജി.എസ്.ടി വേേണോ?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കാൻ തുടങ്ങുകയാണ്.'), ('V', 'V', 'സ്നേഹേ, ആദ്യത്തെ വില്പനയ്ക്ക് തന്നെ ജി.എസ്.ടി നിർബന്ധമാണോ?'), ('A', 'A', 'ഇല്ല, കേരളത്തിന് ഉള്ളിൽ മാത്രമാണെങ്കിൽ ഇളവുണ്ട്.'), ('V', 'wide', 'പാൻ അടിസ്ഥാനമാക്കിയുള്ള എൻറോൾമെൻ്റ് ഉപയോഗിക്കാം.')],
 'ലോക്കൽ വില്പനയാണെങ്കിൽ,\nഇളവ് ലഭ്യമാണ്.', topics.CTAS['gst'][0], theme='new',
 cap_ml='ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ എപ്പോഴാണ് ജി.എസ്.ടി രജിസ്ട്രേഷൻ വേണ്ടത്? കേരളത്തിന് ഉള്ളിലുള്ള വില്പനയ്ക്ക് ഉള്ള ഇളവുകൾ എന്തൊക്കെയാണ്?',
 cap_en='When is GST registration mandatory for online marketplace sellers? Understand the local sales exemptions. What is your experience with online selling?',
 cap_mg='Online vazhi ulpannanagal vilkkumbol eppozhanu GST registration vendathu? Keralathinu ullilla vilpanakku ulla ilavukal enthokkeyanu.')

duo('gd337', 'service_pro', 'B', 'rooftop', 'മസ്കറ്റിൽ ഇരുന്ന്\nഇവന്റ് ബിസിനസ്.\nജി.എസ്.ടി വേേണോ?', [('A', 'wide', 'ശ്യാമേ, വിദേശത്തിരുന്ന് നാട്ടിലെ സർവീസ് ബിസിനസ് നടത്തുന്നു.'), ('V', 'V', 'ആര്യേ, ഇതിനുള്ള ടേൺഓവർ പരിധി എത്രയാണ്?'), ('A', 'A', 'സേവനങ്ങൾക്ക് ഇരുപത് ലക്ഷം രൂപയാണ് പരിധി.'), ('V', 'wide', 'ഇത് കടന്നാൽ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.')],
 'സേവന മേഖലയ്ക്ക്,\nപരിധി ഇരുപത് ലക്ഷം.', topics.CTAS['gst'][0], theme='crm',
 cap_ml='വിദേശത്തിരുന്ന് ഇന്ത്യയിൽ സർവീസ് ബിസിനസ് നടത്തുമ്പോൾ ജി.എസ്.ടി പരിധി ബാധകമാണോ? സേവന മേഖലയിലെ നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Does the turnover limit apply to service businesses managed from abroad? Understand the service sector rules. Let us know your thoughts.',
 cap_mg='Videhathirunnu Indiayil service business nadathumbol GST paridhi baadhakamano? Sevana mekhalayile niyamangal enthokkeyanu.')

duo('gt338', 'new_company', 'A', 'library', '3 കാര്യം:\nവാടകക്കടയ്ക്ക് ജി.എസ്.ടി.\nഉടമയുടെ അനുമതി വേേണോ?', [('A', 'wide', 'അനൂപേ, വാടക കെട്ടിടത്തിലാണ് പുതിയ സ്ഥാപനം തുടങ്ങുന്നത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, രജിസ്ട്രേഷന് ഉടമയുടെ എൻ.ഒ.സി നിർബന്ധമാണോ?'), ('A', 'A', 'അല്ല, രജിസ്റ്റേഡ് വാടകക്കരാർ മാത്രം മതിയാകും.'), ('V', 'wide', 'പുതിയ സർക്കുലർ പ്രകാരം എൻ.ഒ.സി ആവശ്യമേയില്ല.')],
 'വാടകക്കരാർ മതിയാകും,\nഅനുമതി ആവശ്യമില്ല.', topics.CTAS['gst'][0], theme='tip',
 cap_ml='വാടകക്കടയ്ക്ക് ജി.എസ്.ടി എടുക്കുമ്പോൾ ഉടമയുടെ അനുമതി വേണോ? പുതിയ നിയമങ്ങൾ അനുസരിച്ച് എന്തൊക്കെ രേഖകളാണ് വേണ്ടത്?',
 cap_en="Do you need the owner's NOC to get GST for a rented shop? Check the latest circular details. Share your business queries.",
 cap_mg='Vaadakkadakku GST edukkuvolam udmayude anumati veno? Puthiya niyamangal anusarichu enthokke രേഖകളാണ് vendathu.')

duo('gd339', 'nri_business', 'B', 'metro', 'കട പൂട്ടി ദുബായിലേക്ക്.\nജി.എസ്.ടി ആക്ടീവ് ആണ്.', [('A', 'wide', 'കിരണേ, ബിസിനസ് പൂട്ടിയിട്ട് മാസങ്ങളായി, റിട്ടേൺ കൊടുത്തില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇങ്ങനെ വെച്ചാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('A', 'A', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ പോർട്ടൽ ബ്ലോക്ക് ആകാം.'), ('V', 'wide', 'പ്രവർത്തനം ഇല്ലെങ്കിലും നിശ്ചിത റിട്ടേണുകൾ നൽകണം.')],
 'പ്രവർത്തിച്ചില്ലെങ്കിലും,\nറിട്ടേൺ നിർബന്ധം.', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ബിസിനസ് നിർത്തലാക്കിയ ശേഷം ജി.എസ്.ടി റദ്ദാക്കിയില്ലെങ്കിൽ എന്താണ് സംഭവിക്കുക? റിട്ടേൺ നൽകാതിരുന്നാൽ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What happens if you do not cancel GST registration after closing your business? Learn about nil returns and portal compliance. Comment below.',
 cap_mg='Business nirthalaakiya sesham GST raddakkillellin enthanu sambhavikkuka? Return nalkathirunnal undakuna prasnangal enthokkeyanu.')

duo('gd340', 'trader', 'B', 'classroom', 'പരീക്ഷക്കാലം.\n6 മാസം വില്പനയില്ല.\nറിട്ടേൺ വേേണോ?', [('A', 'wide', 'ആദർശേ, കഴിഞ്ഞ ആറുമാസമായി കടയിൽ യാതൊരു വിൽപ്പനയും ഇല്ല.'), ('V', 'V', 'നിമ്മീ, ഈ സമയത്തും ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, വിൽപ്പന ഇല്ലെങ്കിലും റിട്ടേൺ വേണം.'), ('V', 'wide', 'ഇത് പരിധി കഴിഞ്ഞ എല്ലാവർക്കും ബാധകമാണ്.')],
 'വിൽപ്പന ഇല്ലെങ്കിലും,\nറിട്ടേൺ നൽകണം.', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ബിസിനസിൽ ഇടപാടുകൾ ഒന്നും നടക്കാത്ത മാസങ്ങളിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ടോ? കട പൂട്ടിയിട്ടിരിക്കുന്ന കാലത്തെ നിയമങ്ങൾ അറിയാമോ?',
 cap_en='Do you need to file GST returns in months with zero sales? Understand nil return requirements. Drop your questions below.',
 cap_mg='Businessil idapaadukal onnum nadakkatha masangalilum GST return nalkendathundo? Kada poottiyittirikkuna kaalathu niyamangal ariamo?')
