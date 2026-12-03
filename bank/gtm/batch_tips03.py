# gtm tips 03 (3 Dec, 16:17 refill), theme="tip". CURRICULUM gtm angles 7 (what customers bring over time) and 11 (follow-up). Facts only from topics.FACTS_GTM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("jmt009", "first_customers", "A", "pharmacy", "മൂന്ന് മാസം മുമ്പത്തെ\nകസ്റ്റമർ\nഇപ്പോൾ എവിടെ?", [
 ("A", "wide", "പ്രവീണേ, ഓരോ മാസവും പുതിയ കസ്റ്റമർമാരെ എണ്ണുന്നുണ്ട്. അത് മതിയോ?"),
 ("V", "V", "സിനീ, പോരാ. മൂന്ന് മാസം മുമ്പ് വന്നവരുടെ ലിസ്റ്റ് എടുക്ക്. അതിൽ എത്ര പേർ വീണ്ടും വാങ്ങി?"),
 ("A", "A", "അവരെ ഏത് ചാനൽ കൊണ്ടുവന്നു എന്നും നോക്കണോ?"),
 ("V", "V", "അതെ. തിരിച്ചു വരുന്നവരെ തരുന്ന ചാനലിന് കൂടുതൽ സമയം. ഈ ചെക്ക് മാസത്തിൽ ഒരിക്കൽ.")],
 "മാസത്തിൽ ഒരിക്കൽ,\nപഴയ ലിസ്റ്റ്", topics.CTA_GTM, theme="tip",
 cap_ml="ടിപ്പ്: മാസത്തിൽ ഒരിക്കൽ മൂന്ന് മാസം മുമ്പത്തെ കസ്റ്റമർ ലിസ്റ്റ് എടുക്കൂ. എത്ര പേർ വീണ്ടും വാങ്ങി, അവർ ഏത് ചാനൽ വഴി വന്നവരാണ് എന്ന് നോക്കൂ. തിരിച്ചു വരുന്നവരെ തരുന്ന ചാനലിന് കൂടുതൽ സമയം കൊടുക്കൂ. നിങ്ങൾ ഈ ചെക്ക് ചെയ്യാറുണ്ടോ?",
 cap_en="Tip: once a month, pull up the list of customers from three months ago. See how many bought again and which channel brought them. Give more time to the channel that brings people who return. Do you run this check?",
 cap_mg="Tip: maasathil orikkal moonnu maasam mumbatthe customer list edukku. Ethra per veendum vaangi, avar ethu channel vazhi vannavaraanu ennu nokku. Thirichu varunnavare tharunna channel-inu kooduthal samayam kodukku. Ningal ee check cheyyaarundo?")

duo("jmt010", "first_customers", "B", "mobileshop", "അന്വേഷണം വന്നു.\nമറുപടി അടുത്ത ആഴ്ച", [
 ("A", "wide", "ഫഹദേ, അന്വേഷണങ്ങൾ വരുന്നുണ്ട്. പക്ഷേ മിക്കതും ഓർഡറാകുന്നില്ല."),
 ("V", "V", "ഹന്നാ, മൂന്ന് പടി: അന്ന് തന്നെ മറുപടി. അവർ ചോദിച്ചതിന് തന്നെ ഉത്തരം."),
 ("A", "A", "മൂന്നാമത്തേത്?"),
 ("V", "V", "ഉത്തരമില്ലെങ്കിൽ കുറച്ച് ദിവസം കഴിഞ്ഞ് ഒരിക്കൽ മാത്രം ഓർമ്മിപ്പിക്ക്. പിന്നെ ശല്യം ചെയ്യരുത്.")],
 "അന്ന് മറുപടി,\nഒരിക്കൽ ഓർമ്മ", topics.CTA_FIRSTSALE, theme="tip",
 cap_ml="ടിപ്പ്: ഓരോ അന്വേഷണത്തിനും മൂന്ന് പടി. ഒന്ന്: അന്ന് തന്നെ മറുപടി. രണ്ട്: അവർ ചോദിച്ചതിന് തന്നെ ഉത്തരം, നീണ്ട പ്രസംഗമല്ല. മൂന്ന്: മറുപടിയില്ലെങ്കിൽ കുറച്ച് ദിവസം കഴിഞ്ഞ് ഒരിക്കൽ മാത്രം ഓർമ്മിപ്പിക്കുക. നിങ്ങൾ എത്ര വേഗം മറുപടി കൊടുക്കും?",
 cap_en="Tip: three steps for every enquiry. One: reply the same day. Two: answer exactly what they asked, not a long pitch. Three: if they go quiet, remind them once after a few days, then stop. How fast do you reply?",
 cap_mg="Tip: oro anweshanathinum moonnu padi. Onnu: annu thanne marupadi. Randu: avar chodichathinu thanne uttharam, neenda prasangamalla. Moonnu: marupadiyillenkil kurachu divasam kazhinju orikkal maathram ormmippikkuka. Ningal ethra vegam marupadi kodukkum?")
