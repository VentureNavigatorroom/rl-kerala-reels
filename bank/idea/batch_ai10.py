# idea: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd264', 'side_project', 'B', 'office', 'ജോലി വിട്ട്\nബിസിനസ് തുടങ്ങാൻ\nതിടുക്കം വേണ്ട', [('A', 'wide', 'രാഹുലേ, ഈ ഐഡിയയിൽ എനിക്ക് നല്ല വിശ്വാസമുണ്ട്, ജോലി രാജി വെച്ച് തുടങ്ങിയാലോ?'), ('V', 'V', 'നേഹ, ഐഡിയയിൽ വിശ്വാസം പോരാ, കസ്റ്റമേഴ്സ് പണം തരാൻ തയ്യാറാണോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'ഇല്ല, പ്ലാൻ തയ്യാറാക്കി വരുന്നുള്ളൂ, അത് കഴിഞ്ഞാൽ ഫുൾ ടൈം ഇറങ്ങണം.'), ('V', 'wide', 'ജോലിയിൽ ഇരുന്നുകൊണ്ട് തന്നെ ഒരു സൈഡ് പ്രോജക്റ്റായി ആദ്യ ഓർഡറുകൾ എടുക്കൂ.')],
 'ഓർഡർ കിട്ടിയിട്ട്\nജോലി വിടാം', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ജോലി രാജി വെച്ച് ബിസിനസ്സിലേക്ക് ഇറങ്ങുന്നതിന് മുൻപ് നിങ്ങളുടെ ഐഡിയ പരീക്ഷിച്ച് നോക്കൂ. സൈഡ് പ്രോജക്റ്റായി തുടങ്ങി ആദ്യ വരുമാനം കണ്ട ശേഷം മാത്രം വലിയ തീരുമാനങ്ങൾ എടുക്കൂ. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് തോന്നുന്നു?',
 cap_en="Don't rush to quit your job for a business idea. Start it as a side project and validate it with real orders first. What is your opinion on this approach?",
 cap_mg='Joli raji vechu business thudangan thidukkam venda. Side project aayi thudangi adya orders kittunnundo ennu nokku. Ningalkku ithil enthu thonnunnu?')

duo('ivd265', 'build_first', 'A', 'beach', 'കസ്റ്റമറോ സപ്ലയറോ?\nആരെ കണ്ടെത്താനാണ്\nകൂടുതൽ പ്രയാസം?', [('A', 'wide', 'നിഖിലേ, നമ്മുടെ പുതിയ ബിസിനസ്സിൽ സാധനങ്ങൾ തരാൻ ആളുണ്ടല്ലോ, പിന്നെന്താ പ്രശ്നം?'), ('V', 'V', 'ദിവ്യേ, സാധനം തരാൻ ആളുള്ളത് കൊണ്ടുമാത്രം ബിസിനസ് ആകില്ലല്ലോ.'), ('A', 'A', 'പിന്നെ മറ്റെന്താണ് നമ്മൾ ആദ്യം നോക്കേണ്ടത്?'), ('V', 'wide', 'വിശ്വസിക്കാൻ കൊള്ളുന്ന സപ്ലയറെയാണോ അതോ കസ്റ്റമറെയാണോ കിട്ടാൻ പാട് എന്ന് നോക്കൂ.')],
 'ഏറ്റവും വലിയ\nതടസ്സം കണ്ടെത്തൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഏതൊരു ബിസിനസ്സിലും രണ്ട് വശങ്ങളുണ്ട്: കസ്റ്റമറും സപ്ലയറും. ഇതിൽ ആരെ കണ്ടെത്താനാണ് നിങ്ങൾക്ക് ഏറ്റവും ബുദ്ധിമുട്ട് എന്ന് തിരിച്ചറിയുക. നിങ്ങളുടെ ബിസിനസ്സിൽ ഏത് വശമാണ് കടുപ്പം?',
 cap_en='Identify which side is harder to find in your business: customers or reliable suppliers. This insight is crucial for your strategy. Which side is tougher for you?',
 cap_mg='Customer aano supplier aano ningalude businessil kitan paadu? Ithu thirichariyunnathu valare pradhanamanu. Ningalude businessil ethu vashamanu kaduppam?')

