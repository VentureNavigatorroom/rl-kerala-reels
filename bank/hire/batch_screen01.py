# hire: realistic screen reels in the mentor's pattern, 2 Jan 2027. The 60-day replacement promise is the owner's (approved 2 Jan:
# "Hiring video, yeah, put it"), taken from his mentor's script.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
screen, topics, S, C, T = _h.screen, _h.topics, _h.S, _h.C, _h.T
END = "വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ"

screen('hxs001', 'hiring_mistake', 'A', 'വരും, കുറച്ച് ദിവസം.\nപിന്നെ പോകും', [
  ({"t": "chat", "name": "New staff", "msgs": [[0, "സാർ, നാളെ മുതൽ ഞാൻ വരില്ല"], [1, "ഇന്നലെയല്ലേ ട്രെയിനിങ് കഴിഞ്ഞത്?"], [0, "വേറെ ജോലി കിട്ടി"]]},
   "നല്ല ഒരു സ്റ്റാഫിനെ കിട്ടി എന്ന് കരുതി. കുറച്ച് ദിവസം കഴിഞ്ഞ് അയാൾ പോയി."),
  ({"t": "sheet", "title": "Staff 2026", "cols": ["റോൾ", "ചേർന്നത്", "പോയത്"], "rows": [["ബില്ലിംഗ്", "ജൂൺ", "ജൂലൈ"], ["കളക്ഷൻ", "ഓഗസ്റ്റ്", "സെപ്റ്റംബർ"], ["ഓപ്പറേഷൻസ്", "ഒക്ടോബർ", "നവംബർ"], ["മാനേജർ", "ഡിസംബർ", "?"]], "mark": 3},
   "ബില്ലിംഗ്, കളക്ഷൻ, ഓപ്പറേഷൻസ്, മാനേജർ: ഓരോ റോളിലും ഇതേ കഥ."),
  ({"t": "notify", "title": "ഓരോ തവണയും", "items": [["പുതിയ ആളെ തിരയൽ", "ആഴ്ചകൾ", "വീണ്ടും"], ["ട്രെയിനിങ്", "നിങ്ങളുടെ സമയം", "വീണ്ടും"]]},
   "വീണ്ടും തിരയണം, വീണ്ടും പഠിപ്പിക്കണം. സമയം മുഴുവൻ പോകുന്നു."),
  ({"t": "chat", "name": "You", "msgs": [[1, "ശരിയായ ഒരാളെ എവിടെ കിട്ടും?"]]},
   "ഇങ്ങനെ ഒരു പ്രശ്നം നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?"),
  ({"t": "title", "text": "60 ദിവസത്തിനുള്ളിൽ പോയാൽ\nഅടുത്ത ആളെ ഞങ്ങൾ തരും"},
   "നിങ്ങൾക്ക് പറ്റിയ ആളെ ഞങ്ങൾ കണ്ടെത്തി തരാം. 60 ദിവസത്തിനുള്ളിൽ പോയാൽ അടുത്ത ആളെയും തരും.")],
 END, topics.CTAS['hire'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് വന്ന് കുറച്ച് ദിവസം കഴിഞ്ഞ് പോകുന്നുണ്ടോ? നിങ്ങൾക്ക് പറ്റിയ ആളെ ഞങ്ങൾ കണ്ടെത്തി തരാം, 60 ദിവസത്തിനുള്ളിൽ പോയാൽ അടുത്ത ആളെയും തരും. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Do new staff join and leave within days? We find you the right person, and if they leave within 60 days we find the next one. Call or WhatsApp us.',
 cap_mg='Staff vannu kurachu divasam kazhinju pokunnundo? Ningalkku pattiya aale njangal kandethi tharaam, 60 divasathinullil poyaal aduthaaleyum tharum. Vilikkoo, allenkil WhatsApp cheyyoo.')

screen('hxs002', 'tech_hire', 'A', 'പ്രത്യേക സ്കിൽ വേണ്ട ജോലി.\nആളെ കിട്ടുന്നില്ല', [
  ({"t": "sheet", "title": "Candidates (Dec)", "cols": ["പേര്", "സ്കിൽ", "ഇന്റർവ്യൂ"], "rows": [["Arjun", "ഇല്ല", "No"], ["Fathima", "കുറച്ച്", "No"], ["Nithin", "ഇല്ല", "No"], ["Sneha", "?", ""]], "mark": 3, "empty": [[3, 2]]},
   "പ്രത്യേക സ്കില്ലും ക്വാളിഫിക്കേഷനും വേണ്ട ഒരു ജോലിക്ക് ആളെ തിരയുകയാണ്."),
  ({"t": "notify", "title": "ഈ മാസം", "items": [["ഇന്റർവ്യൂ", "പറ്റിയ ആളില്ല", "14"], ["ജോലി", "ഇപ്പോഴും കാലി", "1 മാസം"]]},
   "എത്ര ഇന്റർവ്യൂ നടത്തിയിട്ടും പറ്റിയ ഒരാളെ കിട്ടുന്നില്ല."),
  ({"t": "chat", "name": "Client", "msgs": [[0, "ഓർഡർ എപ്പോൾ തീരും?"], [1, "ആളെ കിട്ടിയിട്ടില്ല, കുറച്ച് കൂടി സമയം വേണം"]]},
   "ആ ഒരു ആളില്ലാത്തതുകൊണ്ട് പണി വൈകുന്നു, ക്ലയന്റ് കാത്തിരിക്കുന്നു."),
  ({"t": "chat", "name": "You", "msgs": [[1, "ഇനിയും എത്ര കാലം തിരയണം?"]]},
   "ഇത് നിങ്ങളുടെ കമ്പനിയിലും നടക്കുന്നുണ്ടോ?"),
  ({"t": "title", "text": "പറ്റിയ ആളെ\nഞങ്ങൾ കണ്ടെത്തി തരാം"},
   "നിങ്ങളുടെ സമയം കളയാതെ പറ്റിയ ആളെ ഞങ്ങൾ കണ്ടെത്തി തരാം.")],
 END, topics.CTAS['hire'][0], theme='crm',
 cap_ml='പ്രത്യേക സ്കിൽ വേണ്ട ജോലിക്ക് പറ്റിയ ആളെ കിട്ടുന്നില്ലേ? നിങ്ങളുടെ സമയം കളയാതെ ഞങ്ങൾ കണ്ടെത്തി തരാം. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Cannot find the right person for a skilled role? We will find them for you without wasting your time. Call or WhatsApp us.',
 cap_mg='Prathyeka skill venda joliykku pattiya aale kittunnille? Ningalude samayam kalayaathe njangal kandethi tharaam. Vilikkoo, allenkil WhatsApp cheyyoo.')
