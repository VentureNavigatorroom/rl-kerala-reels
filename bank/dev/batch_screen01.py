# dev (BUILD): realistic screen reels, 2 Jan 2027, from the owner's mentor call. One business problem per reel, problem first,
# "we have a solution"; the solution is not explained in the video (when they call, we ask about their business and answer).
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
screen, topics, S, C, T = _h.screen, _h.topics, _h.S, _h.C, _h.T
END = "വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ"
SOL = {"t": "title", "text": "ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്"}
CAP_END_ML = " ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ."
CAP_END_EN = " We have a solution for this. Call or WhatsApp us."
CAP_END_MG = " Ithinu njangalude kayyil parihaaram undu. Vilikkoo, allenkil WhatsApp cheyyoo."

screen('dvs001', 'stuck_project', 'A', 'ഒരു കസ്റ്റമർ പോകുന്നത്\nആരും അറിയുന്നില്ല', [
  ({"t": "sheet", "title": "Enquiries FINAL v2", "cols": ["പേര്", "ആവശ്യം", "മറുപടി?"], "rows": [["Harbour Café", "12 ടേബിൾ", "Yes"], ["Rahul T.", "3 ഡെസ്ക്", "Yes"], ["Maya", "40 കസേര", ""], ["Omar K.", "6 സ്റ്റൂൾ", "Yes"], ["Ivy School", "80 ഹുക്ക്", ""]], "mark": 2, "empty": [[2, 2], [4, 2]]},
   "വിലപ്പെട്ട ഒരു കസ്റ്റമറിന്റെ എൻക്വയറി ഷീറ്റിൽ എഴുതി വെച്ചു."),
  ({"t": "chat", "name": "Maya", "msgs": [[0, "40 കസേര വേണം. ഡീറ്റെയിൽസ് അയക്കാമോ?"], [1, "ഇന്ന് തന്നെ അയക്കാം"], [0, "എന്തായി?"], [0, "കുഴപ്പമില്ല, വേറെ കിട്ടി"]]},
   "ആരാണ് ഫോളോ അപ്പ് ചെയ്യേണ്ടത്? ചെയ്തോ ഇല്ലയോ? ആർക്കും അറിയില്ല."),
  ({"t": "notify", "title": "ഈ മാസം", "items": [["ഫോളോ അപ്പ് ബാക്കി", "ആരും വിളിച്ചില്ല", "14"], ["നഷ്ടപ്പെട്ട ഓർഡർ", "വേറെ കടയിൽ", "5"]]},
   "ഉടമസ്ഥനായ നിങ്ങൾ ഇത് അറിയുന്നത് കസ്റ്റമർ പോയതിന് ശേഷമാണ്."),
  ({"t": "chat", "name": "Manager", "msgs": [[1, "ഫോളോ അപ്പ് നോക്കാൻ ഒരാളെ കൂടി എടുക്കണോ?"], [0, "പിന്നെയും ശമ്പളം, ട്രെയിനിങ്…"]]},
   "ഇതിന് വേറെ ഒരു സ്റ്റാഫിനെ വെച്ചാൽ വീണ്ടും ശമ്പളവും ട്രെയിനിങ്ങും."),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['dev'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സ്റ്റാഫ് കസ്റ്റമറെ ഫോളോ അപ്പ് ചെയ്യുന്നുണ്ടോ എന്ന് നിങ്ങൾക്ക് അറിയാമോ?' + CAP_END_ML,
 cap_en='Do you know if your staff really follow up with every customer?' + CAP_END_EN,
 cap_mg='Ningalude staff customer-e follow up cheyyunnundo ennu ariyamo?' + CAP_END_MG)

screen('dvs002', 'app_idea', 'A', 'ആരൊക്കെ പണം\nതരാനുണ്ട്? ഒറ്റ ക്ലിക്കിൽ?', [
  ({"t": "sheet", "title": "Invoices NEW (2)", "cols": ["കസ്റ്റമർ", "തുക", "അടച്ചോ?"], "rows": [["Harbour Café", "Rs 11,500", "no?"], ["Lina Interiors", "Rs 24,000", ""], ["North Gym", "", ""], ["Oak & Co", "Rs 6,400", "paid?"], ["Ivy School", "Rs 9,800", "yes"]], "mark": 1, "empty": [[1, 2], [2, 1]]},
   "പ്രോഡക്റ്റ് വിൽക്കുന്ന കമ്പനിയാണെങ്കിൽ ക്രെഡിറ്റും സ്റ്റോക്കും എക്സലിലും പുസ്തകത്തിലുമാണ്."),
  ({"t": "chat", "name": "Accounts", "msgs": [[1, "Lina എത്ര തരാനുണ്ട്?"], [0, "ഏകദേശം 20,000 ആണെന്ന് തോന്നുന്നു"], [1, "അടച്ചോ?"], [0, "ഒന്ന് നോക്കട്ടെ"]]},
   "ആരൊക്കെ, എത്ര, എത്ര ദിവസമായി തരാനുണ്ട്? ചോദിച്ചാൽ മറുപടി നോക്കട്ടെ."),
  ({"t": "notify", "title": "ഈ മാസം", "items": [["ശമ്പളം", "ടീമിന് കൊടുത്തു", "-Rs 48,000"], ["Lina Interiors", "31 ദിവസം വൈകി", "Rs 24,000"], ["സ്റ്റോക്ക്", "ഏത് തീർന്നു?", "?"]]},
   "ശമ്പളം പോയി. പണം വരാനുള്ളത് എവിടെ കുടുങ്ങി എന്ന് അറിയില്ല."),
  ({"t": "notify", "title": "ഫോണിൽ ഒറ്റ നോട്ടം", "items": [["തരാനുള്ളത്", "ആരൊക്കെ, എത്ര ദിവസം", "?"], ["സ്റ്റോക്ക്", "എവിടെ എത്ര", "?"], ["സ്റ്റാഫ്", "ഇന്ന് എന്ത് ചെയ്തു", "?"]]},
   "ഇതെല്ലാം ലാപ്ടോപ്പ് ഇല്ലാതെ ഫോണിൽ ഒറ്റ ക്ലിക്കിൽ അറിയാൻ പറ്റിയാലോ?"),
  (SOL, "അങ്ങനെ ഒരു സംവിധാനം നിങ്ങൾക്ക് ഞങ്ങൾ റെഡിയാക്കി തരാം.")],
 END, topics.CTAS['dev'][0], theme='crm',
 cap_ml='ആരൊക്കെ പണം തരാനുണ്ട്, എത്ര ദിവസമായി എന്ന് ഒറ്റ ക്ലിക്കിൽ അറിയാമോ?' + CAP_END_ML,
 cap_en='Can you see in one tap who owes you money and for how long?' + CAP_END_EN,
 cap_mg='Aarokke panam tharaanundu, ethra divasamaayi ennu otta clickil ariyamo?' + CAP_END_MG)

screen('dvs003', 'website_needed', 'A', 'പല സ്ഥലത്തുള്ള ക്ലയന്റ്സിനെ\nഎങ്ങനെ നോക്കും?', [
  ({"t": "sheet", "title": "Clients 2026 (old)", "cols": ["ക്ലയന്റ്", "സ്ഥലം", "അവസാന മറുപടി"], "rows": [["Arun Textiles", "ദുബായ്", "12 ദിവസം"], ["Sree Foods", "കോഴിക്കോട്", ""], ["Meera Clinic", "ബാംഗ്ലൂർ", "?"], ["Joy Exports", "കൊച്ചി", "3 ദിവസം"]], "mark": 1, "empty": [[1, 2]]},
   "സർവീസ് കമ്പനിയാണോ? ക്ലയന്റ്സ് പല സ്ഥലത്ത്, നിങ്ങൾ വേറെ സ്ഥലത്ത്."),
  ({"t": "chat", "name": "Sree Foods", "msgs": [[0, "കഴിഞ്ഞ ആഴ്ച പറഞ്ഞ റിപ്പോർട്ട് എവിടെ?"], [1, "ടീമിനോട് ചോദിക്കട്ടെ"], [0, "ഇത് മൂന്നാമത്തെ തവണയാണ്"]]},
   "ഏത് ക്ലയന്റിന്റെ പണി എവിടെ വരെ ആയി എന്ന് ടീമിനോട് ചോദിക്കേണ്ടി വരുന്നു."),
  ({"t": "notify", "title": "ഇന്ന്", "items": [["മറുപടി കൊടുക്കാത്തത്", "പല ക്ലയന്റ്സ്", "9"], ["വൈകിയ പണി", "ആര് ചെയ്യുന്നു?", "4"]]},
   "മെസ്സേജുകൾക്ക് മറുപടി ഇല്ല. കമ്പനിയുടെ പേരാണ് പോകുന്നത്."),
  ({"t": "chat", "name": "You", "msgs": [[1, "ഇത് എക്സലിൽ നോക്കി മടുത്തു"]]},
   "ഇത് നിങ്ങളും നേരിടുന്നുണ്ടോ?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['dev'][0], theme='crm',
 cap_ml='പല സ്ഥലത്തുള്ള ക്ലയന്റ്സിന്റെ പണി എവിടെ വരെയായി എന്ന് ടീമിനോട് ചോദിക്കേണ്ടി വരുന്നുണ്ടോ?' + CAP_END_ML,
 cap_en='Do you have to ask your team where each remote client project stands?' + CAP_END_EN,
 cap_mg='Pala sthalathulla clients-nte pani evide vareyaayi ennu team-nodu chodikkendi varunnundo?' + CAP_END_MG)

screen('dvs004', 'stuck_project', 'A', 'നിങ്ങളുടെ സ്റ്റാഫ് ഇന്ന്\nഎന്ത് ചെയ്തു?', [
  ({"t": "chat", "name": "Sales Team", "msgs": [[1, "ഇന്ന് എത്ര കസ്റ്റമറെ കണ്ടു?"], [0, "ഒരുപാട്"], [1, "എത്ര എണ്ണം?"], [0, "വൈകിട്ട് പറയാം"]]},
   "സ്റ്റാഫ് ഇന്ന് എത്ര സ്ഥലത്ത് പോയി, എത്ര പേരെ കണ്ടു എന്ന് ചോദിച്ചാൽ വൈകിട്ട് പറയാം."),
  ({"t": "sheet", "title": "Staff report (Dec)", "cols": ["സ്റ്റാഫ്", "കണ്ടവർ", "ഓർഡർ"], "rows": [["Vishnu", "", ""], ["Anu", "12?", "2"], ["Faisal", "", ""], ["Reshma", "8", "1"]], "mark": 0, "empty": [[0, 1], [0, 2], [2, 1], [2, 2]]},
   "ഷീറ്റ് പകുതി കാലിയാണ്. ശരിക്കുള്ള കണക്ക് ആർക്കും അറിയില്ല."),
  ({"t": "notify", "title": "ഈ മാസം", "items": [["ശമ്പളം", "4 പേർക്ക്", "-Rs 1,20,000"], ["ഓർഡർ", "എവിടെ നിന്ന്?", "3"]]},
   "ശമ്പളം കൃത്യമായി പോകുന്നു. പണിയുടെ കണക്ക് ഇല്ല."),
  ({"t": "chat", "name": "You", "msgs": [[1, "ഓരോരുത്തരെയും വിളിച്ച് ചോദിക്കാൻ സമയമില്ല"]]},
   "ഇത് നിങ്ങൾക്കും ഉണ്ടോ?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['dev'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സ്റ്റാഫ് ഇന്ന് എന്ത് ചെയ്തു എന്ന് വിളിച്ച് ചോദിക്കാതെ അറിയാമോ?' + CAP_END_ML,
 cap_en='Can you see what your staff did today without calling each of them?' + CAP_END_EN,
 cap_mg='Ningalude staff innu enthu cheythu ennu vilichu chodikkaathe ariyamo?' + CAP_END_MG)

screen('dvs005', 'app_idea', 'A', 'കേരളം മുഴുവൻ സപ്ലൈ.\nസ്റ്റോക്ക് എവിടെ തീർന്നു?', [
  ({"t": "sheet", "title": "Dealers stock (Kerala)", "cols": ["ഡീലർ", "ജില്ല", "സ്റ്റോക്ക്"], "rows": [["Sree Agencies", "തൃശ്ശൂർ", "40"], ["Malabar Traders", "കണ്ണൂർ", ""], ["Kottayam Mart", "കോട്ടയം", "?"], ["TVM Stores", "തിരുവനന്തപുരം", "5"]], "mark": 1, "empty": [[1, 2]]},
   "സ്ഥാപനം എറണാകുളത്ത്. സപ്ലൈ കേരളം മുഴുവൻ. സ്റ്റോക്ക് എവിടെ എത്ര ഉണ്ട്?"),
  ({"t": "chat", "name": "Malabar Traders", "msgs": [[0, "സ്റ്റോക്ക് തീർന്നിട്ട് 4 ദിവസമായി"], [0, "ആരും എടുക്കുന്നില്ല"], [1, "ഇപ്പോഴാണ് അറിയുന്നത്"]]},
   "ഒരു ഡീലറുടെ സ്റ്റോക്ക് തീർന്നത് അറിയുന്നത് നാല് ദിവസം കഴിഞ്ഞ്."),
  ({"t": "notify", "title": "ഈ ആഴ്ച", "items": [["ഫ്രാഞ്ചൈസി എൻക്വയറി", "മറുപടി ഇല്ല", "6"], ["ഇൻവെസ്റ്റർ മെസ്സേജ്", "മറന്നുപോയി", "2"]]},
   "ഫ്രാഞ്ചൈസിക്കും ഇൻവെസ്റ്റർക്കും വന്ന എൻക്വയറികൾ മറ്റു മെസ്സേജുകൾക്കിടയിൽ പോയി."),
  ({"t": "chat", "name": "You", "msgs": [[1, "എല്ലാം ഒരു സ്ഥലത്ത് കാണാൻ പറ്റിയിരുന്നെങ്കിൽ…"]]},
   "ഇങ്ങനെ ഒരു പ്രശ്നം നിങ്ങൾ നേരിടുന്നുണ്ടോ?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['dev'][0], theme='crm',
 cap_ml='ഏത് ഡീലറുടെ സ്റ്റോക്ക് തീർന്നു എന്ന് ദിവസങ്ങൾ കഴിഞ്ഞാണോ അറിയുന്നത്?' + CAP_END_ML,
 cap_en='Do you find out days later that a dealer ran out of stock?' + CAP_END_EN,
 cap_mg='Ethu dealer-nte stock theernnu ennu divasangal kazhinjaano ariyunnathu?' + CAP_END_MG)

screen('dvs006', 'costly_quote', 'A', 'ഒരു മെസ്സേജ് മിസ്സായാൽ\nഒരു ഓർഡർ പോകും', [
  ({"t": "chat", "name": "Instagram", "msgs": [[0, "Hi, ഇതിന്റെ ഡീറ്റെയിൽസ്?"], [0, "Hello?"], [0, "മറുപടി ഇല്ലല്ലോ"]]},
   "ഇൻസ്റ്റാഗ്രാമിലും വാട്സാപ്പിലും ഫോണിലും ഒരേ സമയം എൻക്വയറികൾ വരുന്നു."),
  ({"t": "notify", "title": "വായിക്കാത്തത്", "items": [["WhatsApp", "എൻക്വയറികൾ", "23"], ["Instagram", "DM", "11"], ["Missed calls", "ഇന്ന്", "7"]]},
   "ആർക്കൊക്കെ മറുപടി കൊടുത്തു, ആർക്ക് കൊടുത്തില്ല എന്ന് ഓർക്കാൻ പറ്റുന്നില്ല."),
  ({"t": "sheet", "title": "Leads (copy)", "cols": ["പേര്", "എവിടെ നിന്ന്", "മറുപടി?"], "rows": [["Anjali", "Instagram", ""], ["Rafeek", "WhatsApp", "Yes"], ["Nikhil", "Call", ""], ["Sara", "Instagram", ""]], "mark": 0, "empty": [[0, 2], [2, 2], [3, 2]]},
   "ഒരു മെസ്സേജ് മിസ്സായാൽ, ആ കസ്റ്റമർ അടുത്ത കടയിലേക്ക് പോകും."),
  ({"t": "chat", "name": "Anjali", "msgs": [[0, "വേറെ ഒരിടത്ത് നിന്ന് വാങ്ങി, താങ്ക്സ്"]]},
   "ഇത് നിങ്ങളുടെ ബിസിനസിലും നടക്കുന്നുണ്ടോ?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['dev'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റാഗ്രാമിലും വാട്സാപ്പിലും വരുന്ന എൻക്വയറികൾക്ക് എല്ലാം മറുപടി പോകുന്നുണ്ടോ?' + CAP_END_ML,
 cap_en='Does every enquiry on Instagram, WhatsApp and calls get a reply?' + CAP_END_EN,
 cap_mg='Instagram-ilum WhatsApp-ilum varunna enquiry-kalkku ellaam marupadi pokunnundo?' + CAP_END_MG)
