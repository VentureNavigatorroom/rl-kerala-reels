# pod: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd025', 'comeback_founder', 'B', 'rooftop', 'പരാജയങ്ങൾ കഴിഞ്ഞു വീണ്ടും തുടങ്ങിയോ?', [('A', 'wide', 'ശ്യാമേ, പലതവണ തോറ്റിട്ടും വീണ്ടും തുടങ്ങിയവരുണ്ട്.'), ('V', 'V', 'ആര്യേ, അവരുടെ അനുഭവങ്ങൾ പലർക്കും പ്രചോദനമാണ്.'), ('A', 'A', 'നിങ്ങളുടെ ബിസിനസ്സ് കഥ ഞങ്ങൾക്ക് അയക്കാം.'), ('V', 'wide', 'ഏറ്റവും മികച്ച കഥകൾ ഞങ്ങൾ തിരഞ്ഞെടുക്കും.')],
 'പ്രതിസന്ധികൾ മറികടന്ന്\nവലിയ വിജയം', topics.CTAS['pod'][0], theme='faq',
 cap_ml='പരാജയങ്ങളെ തോൽപ്പിച്ച നിങ്ങളുടെ കഥ ഞങ്ങൾക്ക് അയക്കൂ. MYSTORY എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Send us your comeback story after facing failures. Comment MYSTORY to share.',
 cap_mg='Parajayangale tholpicha ningalude katha njangalku ayakku. MYSTORY ennu comment cheyyuu.')

duo('syd028', 'first_time_founder', 'A', 'metro', 'കഥ അയക്കുമ്പോൾ എന്തൊക്കെ വേണം?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ പേരും നിങ്ങളുടെ വിവരങ്ങളും നൽകണം.'), ('V', 'V', 'അഞ്ജലീ, ഏറ്റവും ബുദ്ധിമുട്ടേറിയ നിമിഷം എന്തായിരുന്നു?'), ('A', 'A', 'ഇത്തരം കാര്യങ്ങൾ വ്യക്തമായി എഴുതി അയക്കുക.'), ('V', 'wide', 'ഞങ്ങൾ നേരിട്ട് പരിശോധിച്ചു ബന്ധപ്പെടും.')],
 'ശരിയായ രീതിയിൽ\nവിവരങ്ങൾ നൽകൂ', topics.CTAS['pod'][0], theme='faq',
 cap_ml='പോഡ്\u200cകാസ്റ്റിനായി വിവരങ്ങൾ അയക്കേണ്ട വിധം അറിയാൻ MYSTORY എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know how to send your details for the podcast. Comment MYSTORY.',
 cap_mg='Podcastinaayi vivarangal ayakക്കേണ്ട vidham ariyaan MYSTORY ennu comment cheyyuu.')

duo('syd029', 'comeback_founder', 'B', 'beach', 'ബിസിനസ്സ് യാത്ര മറ്റുള്ളവരുമായി\nപങ്കിടാം', [('A', 'wide', 'നിഖിലേ, ഓരോ സംരംഭകനും പറയാൻ ഒരു കഥയുണ്ടാകും.'), ('V', 'V', 'ദിവ്യേ, നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര മറ്റുള്ളവർ അറിയണം.'), ('A', 'A', 'അയക്കുന്ന വിവരങ്ങൾ ഞങ്ങളുടെ ടീം പരിശോധിക്കും.'), ('V', 'wide', 'ഈ റീൽ പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാർക്ക് അയക്കൂ.')],
 'കൂട്ടുകാർക്കായി\nഈ റീൽ അയക്കൂ', topics.CTAS['pod'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friends who want to start a new business.',
 cap_mg='Puthiya business thudangan agrahikkunna ningalude kootukarukku ee reel ayachu kodukku.')

