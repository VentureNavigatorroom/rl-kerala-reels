# pod: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd030', 'first_time_founder', 'A', 'rooftop', 'ബിസിനസ്സ് അനുഭവങ്ങൾ മറ്റുള്ളവരുമായി\nപങ്കിടാം', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ ബിസിനസ്സ് പോഡ്കാസ്റ്റിൽ സൗജന്യമായി പങ്കെടുക്കാം.'), ('V', 'V', 'ആര്യേ, അതിന് എന്തൊക്കെ വിവരങ്ങളാണ് നൽകേണ്ടത്?'), ('A', 'A', 'പേര്, ഫോൺ നമ്പർ, ബിസിനസ്സ് കഥ എന്നിവ അയക്കുക.'), ('V', 'wide', 'നല്ല കഥകൾ പോഡ്കാസ്റ്റിലൂടെ ആളുകൾ അറിയും.')],
 'നിങ്ങളുടെ ബിസിനസ്സ് കഥ\nലോകത്തോട് പറയൂ', topics.CTAS['pod'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര പോഡ്\u200cകാസ്റ്റിലൂടെ പങ്കുവെക്കൂ. ഇതിനായി യാതൊരു നിരക്കും നൽകേണ്ടതില്ല. നിങ്ങളുടെ അനുഭവങ്ങൾ മറ്റുള്ളവർക്ക് പ്രചോദനമാകട്ടെ.',
 cap_en='Share your business journey on our podcast for free. Send your story to get featured.',
 cap_mg='Njangalude podcastil ningalude business kadha pankuvekku. MYSTORY enn comment cheyyu.')

duo('syd031', 'small_town_founder', 'B', 'office', 'പോഡ്കാസ്റ്റ് അഭിമുഖത്തിന് പണം നൽകണോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ പോഡ്കാസ്റ്റിൽ വരാൻ പണം നൽകേണ്ടതില്ല.'), ('V', 'V', 'നേഹ, അപ്പോൾ തിരഞ്ഞെടുപ്പ് എങ്ങനെയാണ് നടക്കുന്നത്?'), ('A', 'A', 'അയക്കുന്ന കഥകളിൽ നിന്ന് മികച്ചവ ഞങ്ങളുടെ ടീം തിരഞ്ഞെടുക്കും.'), ('V', 'wide', 'സൗജന്യമായി നിങ്ങളുടെ ബിസിനസ്സ് പങ്കിടാം.')],
 'സൗജന്യമായി നിങ്ങളുടെ\nകഥ പറയാം', topics.CTAS['pod'][0], theme='faq',
 cap_ml='പോഡ്\u200cകാസ്റ്റിൽ പങ്കെടുക്കാൻ പണം നൽകേണ്ടതില്ല. മികച്ച കഥകൾ ഞങ്ങൾ പോഡ്\u200cകാസ്റ്റിലേക്ക് തിരഞ്ഞെടുക്കും. നിങ്ങളുടെ കഥ അയക്കൂ.',
 cap_en='No payment is required to feature on our podcast. Share your story with us today.',
 cap_mg='Podcastil varan cash kodukkenda. Ningalude kadha MYSTORY enn comment cheythu ayyakku.')

duo('syd032', 'student_founder', 'B', 'classroom', 'വിദ്യാർത്ഥി സംരംഭകർക്ക് ഒരു അവസരം', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ ബിസിനസ്സ് പോഡ്കാസ്റ്റിലേക്ക് വിദ്യാർത്ഥികൾക്കും കഥകൾ അയക്കാം.'), ('V', 'V', 'നിമ്മീ, പഠനത്തോടൊപ്പം ചെയ്യുന്ന ബിസിനസ്സ് പറയാൻ പറ്റുമോ?'), ('A', 'A', 'തീർച്ചയായും, നിങ്ങളുടെ പ്രധാന അനുഭവങ്ങളും വെല്ലുവിളികളും അയക്കൂ.'), ('V', 'wide', 'മികച്ച കഥകൾ പോഡ്കാസ്റ്റിൽ ഫീച്ചർ ചെയ്യും.')],
 'നിങ്ങളുടെ തുടക്കം\nമറ്റുള്ളവർക്ക് പ്രചോദനമാകട്ടെ', topics.CTAS['pod'][0], theme='new',
 cap_ml='പഠനത്തോടൊപ്പം ബിസിനസ്സ് ചെയ്യുന്ന വിദ്യാർത്ഥികൾക്കും പോഡ്\u200cകാസ്റ്റിൽ വരാം. നിങ്ങളുടെ അനുഭവങ്ങൾ സൗജന്യമായി പങ്കുവെക്കൂ.',
 cap_en='Student founders can also share their business journey on our podcast for free.',
 cap_mg='Padichukondu business cheyyunna vidhyarthikalkkum podcastil varam. MYSTORY enn comment cheyyu.')

duo('syd033', 'comeback_founder', 'A', 'home', 'പരാജയങ്ങളിൽ നിന്ന് പഠിച്ച കഥകൾ', [('A', 'wide', 'അരുണേ, ഞങ്ങളുടെ ബിസിനസ്സ് പോഡ്കാസ്റ്റിൽ പരാജയ കഥകളും പങ്കുവെക്കാം.'), ('V', 'V', 'സ്നേഹേ, വീണ്ടും തുടങ്ങിയ അനുഭവങ്ങൾ അയക്കാമോ?'), ('A', 'A', 'തീർച്ചയായും, നിങ്ങൾ പഠിച്ച പാഠങ്ങൾ മറ്റുള്ളവർക്ക് സഹായമാകും.'), ('V', 'wide', 'നല്ല കഥകൾ പോഡ്കാസ്റ്റിലൂടെ ഫീച്ചർ ചെയ്യും.')],
 'പരാജയങ്ങൾ നൽകിയ\nപാഠങ്ങൾ പങ്കുവെക്കാം', topics.CTAS['pod'][0], theme='crm',
 cap_ml='ബിസിനസ്സിലെ വീഴ്ചകളിൽ നിന്ന് പഠിച്ച് തിരികെ വന്ന കഥകൾ പങ്കുവെക്കൂ. നിങ്ങളുടെ അനുഭവങ്ങൾ മറ്റുള്ളവർക്ക് വഴികാട്ടിയാകും.',
 cap_en='Share your business comeback stories on our podcast for free.',
 cap_mg='Businessil thirike vanna kadhakal pankuvekku. MYSTORY enn comment cheyyu.')

duo('syt034', 'first_time_founder', 'B', 'metro', '3 കാര്യം: പോഡ്കാസ്റ്റിലേക്ക് കഥ\nഅയക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, ഞങ്ങളുടെ പോഡ്കാസ്റ്റിലേക്ക് കഥ അയക്കുമ്പോൾ പേര് കൃത്യമായി നൽകുക.'), ('V', 'V', 'അഞ്ജലീ, കമ്പനിയുടെ വിവരങ്ങളും കൊടുക്കണമോ?'), ('A', 'A', 'അതെ, ബിസിനസ്സ് ഫോൺ നമ്പറും പ്രധാന അനുഭവവും നൽകണം.'), ('V', 'wide', 'വ്യക്തമായ വിവരങ്ങൾ തിരഞ്ഞെടുപ്പ് എളുപ്പമാക്കും.')],
 'കൃത്യമായ വിവരങ്ങൾ\nനൽകി കഥ അയക്കൂ', topics.CTAS['pod'][0], theme='tip',
 cap_ml='പോഡ്\u200cകാസ്റ്റിലേക്ക് കഥ അയക്കുമ്പോൾ പേര്, ഫോൺ നമ്പർ, ബിസിനസ്സ് വിവരങ്ങൾ എന്നിവ വ്യക്തമായി നൽകുക.',
 cap_en='Tips for sending your business story to get featured on our podcast.',
 cap_mg='Podcastil varan nalla details ayyakku. MYSTORY enn comment cheyyu.')

duo('syd035', 'small_town_founder', 'A', 'beach', 'ചെറിയ നാട്ടിലെ ബിസിനസ്സ് കഥകൾ', [('A', 'wide', 'നിഖിലേ, ഞങ്ങളുടെ ബിസിനസ്സ് പോഡ്കാസ്റ്റ് ഗ്രാമീണ സംരംഭകർക്കും അവസരം നൽകുന്നു.'), ('V', 'V', 'ദിവ്യേ, നാട്ടിലെ ബിസിനസ്സ് അനുഭവങ്ങൾ അയക്കാമോ?'), ('A', 'A', 'തീർച്ചയായും, നിങ്ങളുടെ കഠിനാധ്വാനം ലോകം അറിയട്ടെ.'), ('V', 'wide', 'മികച്ച കഥകൾ സൗജന്യമായി ഫീച്ചർ ചെയ്യും.')],
 'നിങ്ങളുടെ നാടിന്റെ\nകഥ ലോകം അറിയട്ടെ', topics.CTAS['pod'][0], theme='new',
 cap_ml='ചെറിയ നഗരങ്ങളിൽ നിന്നും ഗ്രാമങ്ങളിൽ നിന്നും ബിസിനസ്സ് ചെയ്യുന്നവർക്ക് പോഡ്\u200cകാസ്റ്റിൽ വരാം. നിങ്ങളുടെ കഥ അയക്കൂ.',
 cap_en='Small town founders can feature on our podcast for free. Share your journey.',
 cap_mg='Nattile business kadhakal pankuvekku. MYSTORY enn comment cheyyu.')

